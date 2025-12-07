from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class FIRBase(BaseModel):
    text_original: Optional[str] = None
    language_from: str = "en"
    location_lat: Optional[float] = None
    location_lng: Optional[float] = None

class FIRCreate(FIRBase):
    pass

class FIRResponse(FIRBase):
    id: int
    status: str
    pdf_url: Optional[str] = None
    created_at: datetime
    text_police_format: Optional[str] = None

    class Config:
        orm_mode = True

class HealthCheck(BaseModel):
    status: str
