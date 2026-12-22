from pathlib import Path
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app=FastAPI(title="ClassroomClear decision API",version="0.1.0")
DATA=json.loads((Path(__file__).parents[1]/"data"/"demo.json").read_text())
class AssessmentInput(BaseModel):
    tool_name:str=Field(min_length=2,max_length=80)
    use_case:str=Field(min_length=8,max_length=300)
    student_accounts:bool
    has_dpa:bool
    trains_on_data:bool
@app.get("/health")
def health(): return {"status":"ok","fixture_tools":len(DATA["tools"])}
@app.get("/tools/{tool_id}")
def tool(tool_id:str):
    match=next((item for item in DATA["tools"] if item["id"]==tool_id),None)
    if not match: raise HTTPException(status_code=404,detail="Demo tool not found")
    return match
@app.post("/assess")
def assess(payload:AssessmentInput):
    risk=10;actions=[]
    if payload.student_accounts:risk+=25;actions.append("Confirm age, consent, and account controls")
    if not payload.has_dpa:risk+=35;actions.append("Obtain and review a district DPA")
    if payload.trains_on_data:risk+=30;actions.append("Disable training on district data")
    if not actions:actions.append("Record the approval owner and renewal date")
    status="Hold" if risk>=70 else "Needs review" if risk>=40 else "Ready"
    return {"tool_name":payload.tool_name,"risk":min(risk,100),"status":status,"actions":actions,"demo_only":True}
