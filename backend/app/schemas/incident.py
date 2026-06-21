from pydantic import BaseModel


class IncidentCreate(BaseModel):

    event_type: str
    event_cause: str

    latitude: float
    longitude: float

    address: str

    zone: str
    junction: str

    priority: str
    status: str


class IncidentResponse(BaseModel):

    id: int

    event_type: str
    event_cause: str

    latitude: float
    longitude: float

    address: str

    zone: str
    junction: str

    priority: str
    status: str

    class Config:

        from_attributes = True