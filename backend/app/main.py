from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ServiceRequest as ServiceRequestModel


app = FastAPI(
    title="Dubai SmartServe",
    description="Smart City Service Management Platform",
    version="1.0.0"
)


class ServiceRequestCreate(BaseModel):
    title: str
    description: str
    location: str
    category: str


def request_to_dict(request):
    """Convert a SQLAlchemy model into a response dictionary."""
    return {
        "id": request.id,
        "title": request.title,
        "description": request.description,
        "location": request.location,
        "category": request.category,
        "status": request.status,
    }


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


@app.post("/api/v1/requests")
def create_request(
    request: ServiceRequestCreate,
    db: Session = Depends(get_db)
):
    new_request = ServiceRequestModel(
        title=request.title,
        description=request.description,
        location=request.location,
        category=request.category,
        status="Open"
    )

    db.add(new_request)
    db.commit()
    db.refresh(new_request)

    return {
        "message": "Service request created successfully",
        "request": request_to_dict(new_request)
    }


@app.get("/api/v1/requests")
def get_requests(db: Session = Depends(get_db)):
    statement = select(ServiceRequestModel).order_by(
        ServiceRequestModel.id
    )

    requests = db.scalars(statement).all()

    return {
        "message": "All service requests",
        "total": len(requests),
        "requests": [
            request_to_dict(request) for request in requests
        ]
    }


@app.get("/api/v1/requests/{request_id}")
def get_request_by_id(
    request_id: int,
    db: Session = Depends(get_db)
):
    request = db.get(ServiceRequestModel, request_id)

    if request is None:
        raise HTTPException(
            status_code=404,
            detail="Service request not found"
        )

    return {
        "message": "Service request found",
        "request": request_to_dict(request)
    }


@app.patch("/api/v1/requests/{request_id}/status")
def update_request_status(
    request_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    allowed_statuses = ["Open", "In Progress", "Resolved"]

    if status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status"
        )

    request = db.get(ServiceRequestModel, request_id)

    if request is None:
        raise HTTPException(
            status_code=404,
            detail="Service request not found"
        )

    request.status = status
    db.commit()
    db.refresh(request)

    return {
        "message": "Request status updated successfully",
        "request": request_to_dict(request)
    }


@app.delete("/api/v1/requests/{request_id}")
def delete_request(
    request_id: int,
    db: Session = Depends(get_db)
):
    request = db.get(ServiceRequestModel, request_id)

    if request is None:
        raise HTTPException(
            status_code=404,
            detail="Service request not found"
        )

    db.delete(request)
    db.commit()

    return {
        "message": "Service request deleted successfully",
        "request_id": request_id
    }
