import re
from typing import List
from .mappings import SUBJECT_CLUSTERS, SOP_KEYWORDS, EXPERIENCE_KEYWORDS

def extract_subject_clusters(subjects: List[str]) -> List[str]:
    matched_clusters = []
    for subject in subjects:
        subject_lower = subject.lower().strip()
        for c_id, c_data in SUBJECT_CLUSTERS.items():
            if subject_lower in [s.lower() for s in c_data["subjects"]]:
                if c_id not in matched_clusters:
                    matched_clusters.append(c_id)
            else:
                for s in c_data["subjects"]:
                    if s.lower() in subject_lower:
                        if c_id not in matched_clusters:
                            matched_clusters.append(c_id)
    return matched_clusters

def extract_sop_signals(sop: str) -> List[str]:
    sop_lower = sop.lower()
    matched_keywords = []
    for kw in SOP_KEYWORDS.keys():
        if kw in sop_lower:
            matched_keywords.append(kw)
    return matched_keywords

def classify_experience_domains(desc: str, role: str) -> List[str]:
    text = (desc + " " + role).lower()
    domains = []
    for domain, kws in EXPERIENCE_KEYWORDS.items():
        if any(kw in text for kw in kws):
            domains.append(domain)
    return domains
