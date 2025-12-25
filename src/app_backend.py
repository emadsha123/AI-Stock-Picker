from fastapi import FastAPI 
from fastapi.responses import FileResponse 
from pydantic import BaseModel 
from src.crew import StockPickerCrew 
from pathlib import Path 
from utils import *
import datetime 

#langfuse = setup_trace() 

from langfuse import get_client
 
langfuse = get_client()
 
# Verify connection
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")

from openinference.instrumentation.crewai import CrewAIInstrumentor

CrewAIInstrumentor().instrument(skip_dep_check=True)

app = FastAPI() 
REPORT_DIR = Path("Output")
REPORT_PATH = REPORT_DIR / "decision.md"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

class SectorRequest(BaseModel):
    sector: str 

@app.post("/run") 
def run_agent(data: SectorRequest):

    

    inputs = {
        'sector': data.sector,
        "current_date": str(datetime.datetime.now())
    }

    with langfuse.start_as_current_observation(as_type="span", name="crewai-index-trace"):
        result = StockPickerCrew().crew.kickoff(inputs=inputs)
        #print(result)

    langfuse.flush()
    #result = StockPickerCrew().crew.kickoff(inputs=inputs)

    if not REPORT_PATH.exists():
        return {
            "status": "error",
            "message": "Agent ran but report was not generated"
        }
    
    report_content = REPORT_PATH.read_text(encoding="utf-8")

    return {
        "status": "success",
        "sector": data.sector,
        "report_content": report_content
    }


# @app.get("/download") 
# def download_report():
#     if not REPORT_PATH.exists():
#         return {"error": "Report not found"} 
    
#     return FileResponse(
#         REPORT_PATH,
#         media_type="text/markdown",
#         filename= "decision.md"
#     )