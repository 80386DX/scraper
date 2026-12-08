from dataclasses import dataclass
from typing import Optional
from datetime import date

@dataclass
class JobAd:
    company_name: str
    job_title: str
    city_and_state: Optional[str]
    office_type: Optional[str]
    description: str
    date_posted: Optional[str]  # format: "YYYY-MM-DD"

    def to_dict(self) -> dict:
        """Transforms to object to fit backend of Java."""
        return {
            "companyName": self.company_name,
            "jobTitle": self.job_title,
            "cityAndState": self.city_and_state,
            "officeType": self.office_type,
            "description": self.description,
            "datePosted": self.date_posted
        }