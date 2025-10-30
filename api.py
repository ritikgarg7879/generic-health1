from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any, Optional
import uvicorn

from healthcare_crew import GenericHealthcareCrew


app = FastAPI(title="Agentic Healthcare Crew API")

class RunRequest(BaseModel):
    goal: str
    context: Optional[Dict[str, Any]] = {}

@app.post("/run_crew")
async def run_crew(req: RunRequest):
    try:
        crew = GenericHealthcareCrew()
        raw_result = crew.run(req.goal, req.context)
        return {
            "status": "ok",
            "goal": req.goal,
            "context": req.context,
            "result": raw_result
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

if __name__ == "__main__":
    uvicorn.run("api:app", host="0.0.0.0", port=9000, reload=True)
