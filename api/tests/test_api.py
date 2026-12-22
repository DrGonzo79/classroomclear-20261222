from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
def test_health_and_fixture_count(): assert client.get("/health").json()=={"status":"ok","fixture_tools":4}
def test_high_risk_assessment_names_actions():
    response=client.post("/assess",json={"tool_name":"TutorBot","use_case":"Students upload homework","student_accounts":True,"has_dpa":False,"trains_on_data":True})
    assert response.status_code==200 and response.json()["status"]=="Hold" and response.json()["risk"]==100
    assert "Obtain and review a district DPA" in response.json()["actions"]
def test_low_risk_assessment_is_ready():
    response=client.post("/assess",json={"tool_name":"PlanBot","use_case":"Teacher drafts lessons","student_accounts":False,"has_dpa":True,"trains_on_data":False})
    assert response.json()["status"]=="Ready"
def test_invalid_input_and_missing_tool():
    invalid=client.post("/assess",json={"tool_name":"X","use_case":"tiny","student_accounts":True,"has_dpa":False,"trains_on_data":False})
    assert invalid.status_code==422 and client.get("/tools/nope").status_code==404
