from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List
import os
import datetime

from database.db import get_db
from database.models import User, WasteReport, CollectionTask
from backend.models.schemas import ReportWasteResponse
from backend.agents.decision import decision_agent

router = APIRouter()

# Ensure uploads directory exists
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/report-waste", response_model=ReportWasteResponse)
async def report_waste(
    user_id: int = Form(...),
    quantity: float = Form(...),
    location_lat: float = Form(...),
    location_lon: float = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Save image
    file_path = os.path.join(UPLOAD_DIR, image.filename)
    with open(file_path, "wb") as f:
        content = await image.read()
        f.write(content)

    # Agent: Segregation
    predicted_type = decision_agent.segregation.classify_waste(file_path)

    # Save to DB
    new_report = WasteReport(
        user_id=user_id,
        image_path=file_path,
        predicted_type=predicted_type,
        quantity=quantity,
        location_lat=location_lat,
        location_lon=location_lon
    )
    db.add(new_report)
    db.commit()
    db.refresh(new_report)

    # Agent: Incentive
    points = decision_agent.incentives.assign_points(db, user_id, predicted_type)

    # Agent: Recovery
    facility = decision_agent.recovery.determine_facility(predicted_type)

    return ReportWasteResponse(
        report_id=new_report.id,
        predicted_type=predicted_type,
        points_earned=points,
        facility=facility
    )

@router.get("/dashboard-data")
def get_dashboard_data(db: Session = Depends(get_db)):
    # Total reports
    total_reports = db.query(WasteReport).count()
    # Mocking area status for a central point
    status = decision_agent.monitoring.get_area_status(db, 0.0, 0.0)
    
    # Waste breakdown
    wet = db.query(WasteReport).filter(WasteReport.predicted_type == "Wet").count()
    dry = db.query(WasteReport).filter(WasteReport.predicted_type == "Dry").count()
    recyclable = db.query(WasteReport).filter(WasteReport.predicted_type == "Recyclable").count()
    hazardous = db.query(WasteReport).filter(WasteReport.predicted_type == "Hazardous").count()
    
    # Locations for heatmap
    reports = db.query(WasteReport).all()
    locations = [{"lat": r.location_lat, "lon": r.location_lon, "type": r.predicted_type} for r in reports]

    return {
        "total_reports": total_reports,
        "area_status": status,
        "breakdown": {"Wet": wet, "Dry": dry, "Recyclable": recyclable, "Hazardous": hazardous},
        "locations": locations
    }

@router.get("/routes")
def get_routes(db: Session = Depends(get_db)):
    # Fetch pending reports
    reports = db.query(WasteReport).all()
    if not reports:
        return {"routes": []}
    
    locations_input = [{"id": r.id, "lat": r.location_lat, "lon": r.location_lon} for r in reports]
    optimized_order = decision_agent.optimization.optimize_routes(locations_input)
    
    # Return actual coordinates in order
    ordered_coords = []
    for loc_id in optimized_order:
        report = next((r for r in reports if r.id == loc_id), None)
        if report:
            ordered_coords.append({"id": report.id, "lat": report.location_lat, "lon": report.location_lon, "type": report.predicted_type})
            
    return {"optimized_route": ordered_coords}

@router.get("/predictions")
def get_predictions():
    # Predict for tomorrow
    tomorrow = datetime.date.today() + datetime.timedelta(days=1)
    demand = decision_agent.prediction.predict_demand(tomorrow)
    return {"expected_demand_kg": demand, "date": str(tomorrow)}
