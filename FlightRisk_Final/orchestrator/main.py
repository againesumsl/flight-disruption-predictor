from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import httpx, asyncio
app=FastAPI(title="FlightRisk integrated assessment", root_path="/api")
A="http://model-a:8000"; B="http://model-b:8000"
class Flight(BaseModel):
    carrier:str; origin:str; destination:str
    dep_time:int=Field(ge=0,le=2359); arr_time:int=Field(ge=0,le=2359)
    elapsed_time:int=Field(gt=0); distance:int=Field(gt=0)
    day_of_week:int=Field(ge=1,le=7); month:int=Field(ge=1,le=12)
class Assessment(BaseModel):
    flight:Flight
    aircraft_id:str=Field(pattern=r'^AC-[0-9]+$')
async def fetch(c,method,url,**kw):
    try:
        r=await c.request(method,url,**kw); r.raise_for_status(); return r.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(422 if e.response.status_code in (404,422) else 502, f"Upstream {e.response.status_code}: {e.response.text[:250]}") from e
    except httpx.RequestError as e: raise HTTPException(503,"Model service unavailable") from e
@app.get('/aircraft')
async def aircraft():
    async with httpx.AsyncClient(timeout=30) as c: return await fetch(c,'GET',B+'/aircraft-list')
def combine(flight,components,materials):
    lookup={(m['Hub'],m['Part_Number']):m for m in materials}
    rows=[]
    for r in components:
        m=lookup.get((r['Base_Airport'],r['Part_Number']))
        rows.append({**r,'material':m,'review': 'No matching inventory record' if m is None else 'Review zero stock' if m['Stock']==0 else 'Review backorders' if m['Backorders']>0 else 'Review part availability'})
    rows.sort(key=lambda r:r['Risk'],reverse=True)
    matched=[r['material']['Risk'] for r in rows if r['material'] is not None]
    return {'flight_risk':flight['risk_score'],'snapshot':rows[0]['Date'],'base':rows[0]['Base_Airport'],'component_count':len(rows),'max_component_risk':rows[0]['Risk'],'max_matched_shortage_risk':max(matched) if matched else None,'matched_components':len(matched),'components':rows,'synthetic_assignment':True}
@app.post('/assessment')
async def assessment(x:Assessment):
    if x.flight.dep_time%100>=60 or x.flight.arr_time%100>=60: raise HTTPException(422,'Invalid HHMM time')
    async with httpx.AsyncClient(timeout=30) as c:
        flight,components=await asyncio.gather(fetch(c,'POST',A+'/predict',json=x.flight.model_dump()),fetch(c,'GET',B+'/aircraft/'+x.aircraft_id))
        if not components: raise HTTPException(404,'No component records')
        materials=await fetch(c,'GET',B+'/materials',params={'hub':components[0]['Base_Airport'],'limit':500})
    return combine(flight,components,materials)
