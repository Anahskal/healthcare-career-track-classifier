TRACKS = {
    "T01": "Healthcare Administration, Operations, Quality & Risk",
    "T02": "Healthcare Consulting & Advisory",
    "T03": "Healthcare Finance, Payer Strategy & Value-Based Care",
    "T04": "Behavioral Health & Human Services Management",
    "T05": "Public, Community & Global Health Programs",
    "T06": "Population Health Analytics, Epidemiology & Outcomes Research",
    "T07": "Health Policy, Economics & Advocacy",
    "T08": "Environmental, Occupational & Climate Health",
    "T09": "Digital Health, Informatics & Data Governance",
    "T10": "Life Sciences, Clinical Research & Regulatory Management",
    "T11": "Healthcare Entrepreneurship, Product & Innovation"
}

DEGREES = {
    "MHA": "Master of Health Administration",
    "MPH": "Master of Public Health",
    "MSHI": "Master of Science in Health Informatics",
    "MBA-HC": "MBA with Healthcare Concentration"
}

SUBJECT_CLUSTERS = {
    "C1": {"name": "Life Sciences", "subjects": ["biology", "anatomy", "physiology", "biochemistry", "microbiology", "genetics", "pathology"], "degrees": ["MPH", "MSHI"], "tracks": ["T06", "T10", "T08"]},
    "C2": {"name": "Physical Sciences", "subjects": ["physics", "chemistry", "environmental chemistry", "earth science"], "degrees": ["MPH"], "tracks": ["T08", "T10"]},
    "C3": {"name": "Quant & Analytical", "subjects": ["statistics", "biostatistics", "calculus", "data science", "econometrics"], "degrees": ["MPH", "MSHI", "MBA-HC"], "tracks": ["T06", "T09", "T03"]},
    "C4": {"name": "Social & Behavioral", "subjects": ["psychology", "sociology", "social work", "community studies", "anthropology", "gender studies", "community development", "health & society", "social research methods"], "degrees": ["MPH", "MHA"], "tracks": ["T04", "T05"]},
    "C5": {"name": "Business & Management", "subjects": ["accounting", "finance", "economics", "marketing", "management", "hr", "entrepreneurship", "financial accounting", "corporate finance", "cost accounting", "business law", "taxation", "auditing"], "degrees": ["MBA-HC", "MHA"], "tracks": ["T03", "T02", "T11", "T01"]},
    "C6": {"name": "Health & Clinical", "subjects": ["public health", "epidemiology", "clinical medicine", "health policy", "pharmacology", "global health", "community medicine", "oral medicine", "dental surgery", "geriatric nursing", "community health nursing", "mental health nursing", "nursing administration", "nursing"], "degrees": ["MHA", "MPH", "MSHI"], "tracks": ["T01", "T05", "T07", "T10"]},
    "C7": {"name": "Information Technology", "subjects": ["computer science", "python", "sql", "database mgmt", "cybersecurity", "cloud", "software engineering", "data structures", "algorithms", "database systems", "java", "machine learning", "cloud computing"], "degrees": ["MSHI", "MBA-HC"], "tracks": ["T09", "T11", "T06"]},
    "C8": {"name": "Policy, Law & Ethics", "subjects": ["political science", "healthcare law", "public policy", "regulatory affairs", "bioethics", "indian politics", "constitutional law", "international relations", "political philosophy", "public administration"], "degrees": ["MPH", "MHA"], "tracks": ["T07", "T08", "T10"]},
    "C9": {"name": "Comm & Humanities", "subjects": ["english", "writing", "journalism", "public speaking", "philosophy", "history"], "degrees": ["MHA", "MPH"], "tracks": ["T05", "T07"]},
    "C10": {"name": "Engineering & Systems", "subjects": ["industrial engineering", "biomedical engineering", "quality mgmt", "lean/six sigma"], "degrees": ["MSHI", "MHA"], "tracks": ["T01", "T09", "T11"]}
}

SOP_KEYWORDS = {
    "leadership": {"tracks": ["T01"], "degrees": ["MHA"]},
    "operations": {"tracks": ["T01"], "degrees": ["MHA"]},
    "quality improvement": {"tracks": ["T01"], "degrees": ["MHA"]},
    "organizational leadership": {"tracks": ["T01"], "degrees": ["MHA"]},
    "managing long-term care": {"tracks": ["T01"], "degrees": ["MHA"]},
    "memory care": {"tracks": ["T04", "T01"], "degrees": ["MHA"]},
    "equity": {"tracks": ["T05"], "degrees": ["MPH"]},
    "outreach": {"tracks": ["T05"], "degrees": ["MPH"]},
    "social determinants": {"tracks": ["T05", "T04"], "degrees": ["MPH"]},
    "population health": {"tracks": ["T06", "T05"], "degrees": ["MPH"]},
    "community health": {"tracks": ["T05"], "degrees": ["MPH"]},
    "revenue cycle": {"tracks": ["T03"], "degrees": ["MBA-HC"]},
    "payer": {"tracks": ["T03"], "degrees": ["MBA-HC"]},
    "capital allocation": {"tracks": ["T03"], "degrees": ["MBA-HC"]},
    "cfo": {"tracks": ["T03"], "degrees": ["MBA-HC"]},
    "policy": {"tracks": ["T07"], "degrees": ["MPH"]},
    "legislation": {"tracks": ["T07"], "degrees": ["MPH"]},
    "advocacy": {"tracks": ["T07"], "degrees": ["MPH"]},
    "government": {"tracks": ["T07"], "degrees": ["MPH"]},
    "ehr": {"tracks": ["T09"], "degrees": ["MSHI"]},
    "fhir": {"tracks": ["T09"], "degrees": ["MSHI"]},
    "interoperability": {"tracks": ["T09"], "degrees": ["MSHI"]},
    "clinical decision support": {"tracks": ["T09"], "degrees": ["MSHI"]},
    "informatics": {"tracks": ["T09"], "degrees": ["MSHI"]},
    "epidemiology": {"tracks": ["T06"], "degrees": ["MPH"]},
    "biostatistics": {"tracks": ["T06"], "degrees": ["MPH"]},
    "startup": {"tracks": ["T11"], "degrees": ["MBA-HC"]},
    "product": {"tracks": ["T11", "T09"], "degrees": ["MBA-HC"]},
    "clinical trials": {"tracks": ["T10"], "degrees": ["MPH", "MBA-HC"]},
    "regulatory affairs": {"tracks": ["T10"], "degrees": ["MPH"]},
    "transition from clinical": {"tracks": ["T01"], "degrees": ["MHA"]}
}

STRENGTH_MAP = {
    "leadership": {"tracks": ["T01"], "degrees": ["MHA"]},
    "social intelligence": {"tracks": ["T05", "T04"], "degrees": ["MPH"]},
    "judgment": {"tracks": ["T03", "T02"], "degrees": ["MBA-HC"]},
    "curiosity": {"tracks": ["T09", "T06"], "degrees": ["MSHI"]},
    "teamwork": {"tracks": ["T01"], "degrees": ["MHA"]},
    "kindness": {"tracks": ["T04", "T05"], "degrees": ["MPH"]},
    "perspective": {"tracks": ["T01", "T07"], "degrees": ["MHA"]},
    "honesty": {"tracks": ["T01", "T03"], "degrees": []},
    "fairness": {"tracks": ["T05", "T07"], "degrees": ["MPH"]},
    "perseverance": {"tracks": ["T03", "T09"], "degrees": []},
    "love of learning": {"tracks": ["T06", "T09"], "degrees": ["MSHI"]},
    "creativity": {"tracks": ["T11", "T09"], "degrees": ["MBA-HC"]},
    "prudence": {"tracks": ["T03", "T01"], "degrees": ["MBA-HC"]},
    "self-regulation": {"tracks": ["T03", "T10"], "degrees": []},
    "gratitude": {"tracks": ["T04"], "degrees": []}
}

EXPERIENCE_KEYWORDS = {
    "clinical": ["hospital", "clinic", "ward", "nursing", "dental", "medical"],
    "tech": ["ehr", "software", "developer", "cloud", "data", "integration"],
    "finance": ["audit", "finance", "accounting", "cfo", "deloitte"],
    "community": ["ngo", "community", "outreach", "rural"],
    "policy": ["think tank", "government", "policy", "advocacy", "legislation"]
}

EXPERIENCE_MAPPING = {
    "clinical": {"tracks": ["T01", "T10"], "degrees": ["MHA"]},
    "tech": {"tracks": ["T09", "T06", "T11"], "degrees": ["MSHI"]},
    "finance": {"tracks": ["T03", "T02"], "degrees": ["MBA-HC"]},
    "community": {"tracks": ["T05", "T04"], "degrees": ["MPH"]},
    "policy": {"tracks": ["T07"], "degrees": ["MPH"]}
}
