import json
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Experience:
    role: str
    organization: str
    duration_years: float
    description: str = ""

@dataclass
class Education:
    degree: str
    major: str
    gpa: float = 0.0
    subjects: List[str] = field(default_factory=list)

@dataclass
class Candidate:
    id: str
    education: Education
    experience: List[Experience]
    strengths: List[str]
    sop: str

    @classmethod
    def from_dict(cls, data: dict):
        edu_data = data.get("education", {})
        edu = Education(
            degree=edu_data.get("degree", ""),
            major=edu_data.get("major", ""),
            gpa=edu_data.get("gpa", 0.0),
            subjects=edu_data.get("subjects", [])
        )
        
        exps = []
        for exp in data.get("experience", []):
            exps.append(Experience(
                role=exp.get("role", ""),
                organization=exp.get("organization", ""),
                duration_years=exp.get("duration_years", 0.0),
                description=exp.get("description", "")
            ))
            
        return cls(
            id=data.get("id", "Unknown"),
            education=edu,
            experience=exps,
            strengths=data.get("strengths", []),
            sop=data.get("sop", "")
        )
