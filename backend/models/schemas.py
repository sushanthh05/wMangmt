from pydantic import BaseModel

class ReportWasteResponse(BaseModel):
    report_id: int
    predicted_type: str
    points_earned: int
    facility: str

class UserSchema(BaseModel):
    id: int
    name: str
    points: int
    
    class Config:
        from_attributes = True
