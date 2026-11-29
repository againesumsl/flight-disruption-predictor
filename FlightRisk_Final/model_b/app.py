from pathlib import Path
from functools import lru_cache
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field, ConfigDict

ROOT=Path(__file__).parent/'artifacts'
app=FastAPI(title='FlightRisk AI | Model B',version='2.0.0',description='Synthetic decision support only. Not for operational aviation decisions.')
@lru_cache
def report(name):
    return pd.read_csv(ROOT/f'{name}.csv')
def records(frame):
    return frame.astype(object).where(pd.notna(frame),None).to_dict('records')
@lru_cache
def model(target):
    return joblib.load(ROOT/f'{target}_deployment.joblib')
class Component(BaseModel):
    model_config=ConfigDict(extra='forbid',allow_inf_nan=False)
    Part_Number:str
    Aircraft_Family:str
    Age_hours:float=Field(ge=0)
    MTBF_Hours:float=Field(gt=0)
    Daily_Flight_Hours:float=Field(ge=0,le=24)
class Material(BaseModel):
    model_config=ConfigDict(extra='forbid',allow_inf_nan=False)
    Part_Number:str
    Hub:str
    Stock:int=Field(ge=0)
    Open_PO:int=Field(ge=0)
    Backorders:int=Field(ge=0)
    Average_Lead_Days:float=Field(gt=0)
    On_Time_Delivery_Rate:float=Field(ge=0,le=1)
class Scenario(BaseModel):
    baseline:Material
    proposed_stock:int=Field(ge=0)
    proposed_lead_days:float=Field(gt=0)
def predict(target, data):
    try: m=model(target)
    except Exception as e: raise HTTPException(503,'Model unavailable: verify pinned dependencies') from e
    prep=m.steps[0][1]
    for col,values in zip(prep.transformers_[0][2],prep.named_transformers_['category'].categories_):
        if data[col] not in values: raise HTTPException(422,f'Unknown {col}')
    p=float(m.predict_proba(pd.DataFrame([data])[list(m.feature_names_in_)])[0,1])
    return {'target':target,'risk':p,'horizon_days':30,'model_version':'2.0.0','synthetic':True,'warning':'Not validated for operational use; numeric inputs may extrapolate beyond training data.'}
@app.get('/health')
def health():
    try:
        for t in ('Failure_30d','Shortage_30d'): model(t)
    except Exception as e: raise HTTPException(503,'Model loading failed; check dependencies') from e
    return {'status':'ok','synthetic':True}
@app.get('/model-info')
def info(): return {'version':'2.0.0','synthetic':True,'evaluation':'2025 reused holdout; correlated snapshots','metrics':records(report('selected_model_metrics'))}
@app.get('/fleet')
def fleet():
    f=report('Failure_30d_risk_queue'); s=report('Shortage_30d_risk_queue')
    return {'snapshot':str(f.Date.iloc[0]),'aircraft_with_active_records':int(f.Aircraft_ID.nunique()),'active_components':len(f),'material_positions':len(s),'zero_stock_positions':int((s.Stock==0).sum()),'synthetic':True}
@app.get('/aircraft/{aircraft_id}')
def aircraft(aircraft_id:str):
    f=report('Failure_30d_risk_queue'); f=f[f.Aircraft_ID==aircraft_id]
    if f.empty: raise HTTPException(404,'Aircraft not found')
    return records(f.sort_values('Risk',ascending=False))
@app.get('/materials')
def materials(hub:str|None=None,limit:int=Query(50,ge=1,le=500)):
    f=report('Shortage_30d_risk_queue'); f=f if hub is None else f[f.Hub==hub]
    return records(f.nlargest(limit,'Risk'))
@app.get('/register')
def register(hub:str|None=None,limit:int=Query(50,ge=1,le=500)):
    f=report('integrated_risk_register'); f=f if hub is None else f[f.Base_Airport==hub]
    return records(f.nlargest(limit,'Failure_risk'))
@app.post('/predict/component')
def component(x:Component): return predict('Failure_30d',x.model_dump())
@app.post('/assess/readiness')
def readiness(x:Material): return predict('Shortage_30d',x.model_dump())
@app.post('/scenario')
def scenario(x:Scenario):
    a=x.baseline.model_dump(); b={**a,'Stock':x.proposed_stock,'Average_Lead_Days':x.proposed_lead_days}
    p=predict('Shortage_30d',a); q=predict('Shortage_30d',b)
    return {'baseline':p,'proposed':q,'risk_difference':q['risk']-p['risk'],'warning':'Model sensitivity only; not a causal estimate.'}


@app.get('/aircraft-list')
def aircraft_list():
    f=report('Failure_30d_risk_queue')
    return records(f[['Aircraft_ID','Base_Airport']].drop_duplicates().sort_values('Aircraft_ID'))
