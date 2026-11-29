from fastapi.testclient import TestClient
from app import app
c=TestClient(app)
def test_fleet():
    r=c.get('/fleet'); assert r.status_code==200; assert r.json()['active_components']==4973; assert r.json()['zero_stock_positions']==48
def test_reports():
    assert c.get('/model-info').status_code==200
    assert c.get('/aircraft/AC-026').status_code==200
    assert c.get('/aircraft/unknown').status_code==404
    assert len(c.get('/materials?limit=3').json())==3
    assert len(c.get('/register?limit=3').json())==3
    assert c.get('/materials?limit=0').status_code==422

def test_validation():
    assert c.post('/predict/component',json={}).status_code==422

def test_live_predictions():
    assert c.get('/health').status_code==200
    a={'Part_Number':'ENV-03','Aircraft_Family':'Family B','Age_hours':4200,'MTBF_Hours':5000,'Daily_Flight_Hours':10}
    b={'Part_Number':'ENV-03','Hub':'ORD','Stock':1,'Open_PO':3,'Backorders':0,'Average_Lead_Days':45,'On_Time_Delivery_Rate':0.9}
    for path,data in [('/predict/component',a),('/assess/readiness',b)]:
        r=c.post(path,json=data); assert r.status_code==200,r.text; assert 0<=r.json()['risk']<=1
    assert c.post('/scenario',json={'baseline':b,'proposed_stock':3,'proposed_lead_days':30}).status_code==200
