
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Dubai SmartServe",
    description="Smart City Service Management Platform",
    version="1.0.0"
)

# Temporary storage for service requests
requests_db = []

# Request data structure
class ServiceRequest(BaseModel):
    title: str
    description: str
    location: str
    category: str


@app.get("/")
def home():
    return {
        "message": "Welcome to Dubai SmartServe",
        "status": "Running"
    }


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy"
    }


# Create a service request
@app.post("/api/v1/requests")
def create_request(request: ServiceRequest):

    new_request = {
        "id": len(requests_db) + 1,
        "title": request.title,
        "description": request.description,
        "location": request.location,
        "category": request.category,
        "status": "Open"
    }

    requests_db.append(new_request)

    return {
        "message": "Service request created successfully",
        "request": new_request
    }


# View all service requests
@app.get("/api/v1/requests")
def get_requests():

    return {
        "message": "All service requests",
        "total": len(requests_db),
        "requests": requests_db
    }

# View one service request by ID
@app.get("/api/v1/requests/{request_id}")
def get_request_by_id(request_id: int):

    for request in requests_db:
        if request["id"] == request_id:
            return {
                "message": "Service request found",
                "request": request
            }

    raise HTTPException(
        status_code=404,
        detail="Service request not found"
    )

# Update service request status
@app.patch("/api/v1/requests/{request_id}/status")
def update_request_status(request_id: int, status: str):

    allowed_statuses = ["Open", "In Progress", "Resolved"]

    if status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status"
        )

    for request in requests_db:
        if request["id"] == request_id:
            request["status"] = status

            return {
                "message": "Request status updated successfully",
                "request": request
            }

    raise HTTPException(
        status_code=404,
        detail="Service request not found"
    )
# Delete a service request
@app.delete("/api/v1/requests/{request_id}")
def delete_request(request_id: int):

    for request in requests_db:
        if request["id"] == request_id:
            requests_db.remove(request)

            return {
                "message": "Service request deleted successfully",
                "request_id": request_id
            }

    raise HTTPException(
        status_code=404,
        detail="Service request not found"
    )