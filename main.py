import json
import sys
import os
from src.models import Candidate
from src.engine import ClassifierEngine

def main():
    input_file = "candidates.json"
    output_file = "output.json"

    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        sys.exit(1)

    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    engine = ClassifierEngine()
    results = {}

    for cand_data in data:
        candidate = Candidate.from_dict(cand_data)
        prediction = engine.predict(candidate)
        results[candidate.id] = prediction
        print(f"--- Processed {candidate.id} ---")
        for i, track in enumerate(prediction['top_career_tracks']):
            print(f"Top {i+1} Track: {track['track_name']}")
            print(f"Rationale: {track['rationale']}")
        print(f"Recommended Degree: {prediction['recommended_degree']['degree']}")
        print(f"Rationale: {prediction['recommended_degree']['rationale']}\n")

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)
    
    print(f"Successfully processed {len(data)} candidates. Results saved to {output_file}")

if __name__ == "__main__":
    main()
