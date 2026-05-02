# Healthcare Career Track Classifier

A rules-based classification engine designed to recommend the top healthcare career tracks and graduate degree programs for prospective candidates based on their academic background, prior professional experience, stated purpose (SOP), and core strengths. 

This engine acts as a multi-signal deterministic decision system by matching and aggregating weighted criteria configured internally.

## Code Architecture Tree

```text
healthcare-career-track-classifier/
├── candidates.json        # Test suite containing sample candidate profiles in JSON format
├── main.py                # Main execution script running candidates through the engine
├── output.json            # Final scoring outputs containing predictions and rationales
└── src/
    ├── __init__.py
    ├── engine.py          # Core logic combining individual component scores and rankings
    ├── mappings.py        # Static configurations (Tracks, Degrees, Clusters, Keywords)
    ├── models.py          # Dataclasses defining Candidate, Education, and Experience
    └── parser.py          # Extraction and parsing utilities for JSON parsing and keyword lookup
```

## Setup & Steps of Execution

### Prerequisites
- Python 3.8+ installed on your system.
- Standard libraries are used natively. No external python packages are required.

### 1. Configure Candidates
Place any candidate profiles in `candidates.json` according to the core schema:

```json
{
  "id": "Candidate_ID",
  "education": {
    "degree": "BA",
    "major": "Sociology",
    "gpa": 3.7,
    "subjects": ["sociology"]
  },
  "experience": [
    {
      "role": "Title",
      "organization": "Company",
      "duration_years": 2.0,
      "description": "Role details"
    }
  ],
  "strengths": ["Leadership"],
  "sop": "Statement of Purpose text highlighting intent"
}
```

### 2. Run the Classification Pipeline
Execute the main classification process by running the application from the root directory:

```bash
python main.py
```

### 3. Review Findings
The system will process every candidate in `candidates.json` and output summarizations to standard output. 

A permanent, detailed record of the candidates' classifications will be produced locally in `output.json`.
