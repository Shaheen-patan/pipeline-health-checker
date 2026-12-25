from fastapi import FastAPI, Path, HTTPException
from pydantic import BaseModel, Field,field_validator

app = FastAPI()

class HealthCheckRequest(BaseModel):
    job_log : str
    
def check_pipeline_health(request:HealthCheckRequest):
    if not request.job_log.strip():
        raise HTTPException(
            status_code=400,
            detail="Job log cannot be empty"
    )
    try:
        lines = request.job_log.splitlines()

        errors = []

        for line in lines:
            if "ERROR" in line.upper():
                errors.append(line)
        error_count = len(errors)   
                
        if "FAILED" in request.job_log.upper():
            status = "Failed"
            severity = "High"
        elif error_count > 0:
            status = "Warning"
            severity = "Medium"
        else:
            status = "Complete"
            severity = "Low"    
        
        return {"pipeline_status": status,
                "error_count": error_count,
                "severity": severity}
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to analyse pipeline log"
    )
app.add_api_route(
    "/check-health",
    check_pipeline_health,
    methods = ["POST"]
)