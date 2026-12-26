from datetime import date
from typing import Literal

from pydantic import BaseModel, ValidationError, field_validator


class IncidentRecord(BaseModel):
    location: str
    incident_type: str
    severity: Literal["LOW", "MEDIUM", "HIGH"]
    report_date: date

    @field_validator("report_date")
    @classmethod
    def not_in_future(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("report date cannot be in the future")
        return value


if __name__ == "__main__":
    good = IncidentRecord(
        location="Kumasi Central Market",
        incident_type="Fire",
        severity="HIGH",
        report_date="2026-12-01",
    )
    print(good)

    try:
        bad = IncidentRecord(
            location="Accra",
            incident_type="flood",
            severity="HIGH",
            report_date="2027-06-01",
        )
        print(bad)
    except ValidationError as e:
        print("NEEDS HUMAN REVIEW")
        print(e.error_count(), "problems found")
        print(e)
