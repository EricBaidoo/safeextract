from pydantic import BaseModel, ValidationError
from typing import Literal

class IncidentRecord(BaseModel):
    location: str
    incident_type: str
    severity: Literal["LOW", "MEDIUM", "HIGH"]

good = IncidentRecord(location="Kumasi Central Market", incident_type="Fire", severity="HIGH")
print(good)

try:
    bad = IncidentRecord(location=42, incident_type=None, severity= "very high")
    print(bad)
except ValidationError as e:
    print("NEEDS HUMAN REVIEW")
    print(e.error_count(), "problems found")
    print(e)
