import math
from typing import Dict, Any, Tuple
from .models import Candidate
from .mappings import (
    TRACKS, DEGREES, SUBJECT_CLUSTERS, SOP_KEYWORDS, 
    STRENGTH_MAP, EXPERIENCE_MAPPING
)
from .parser import (
    extract_subject_clusters, extract_sop_signals, classify_experience_domains
)

class ClassifierEngine:
    def __init__(self):
        self.weights = {
            "sop": 0.35,
            "academics": 0.25,
            "experience": 0.30,
            "strengths": 0.10
        }

    def predict(self, candidate: Candidate) -> Dict[str, Any]:
        track_scores = {tid: 0.0 for tid in TRACKS.keys()}
        degree_scores = {did: 0.0 for did in DEGREES.keys()}
        
        clusters = extract_subject_clusters(candidate.education.subjects)
        for cid in clusters:
            c_data = SUBJECT_CLUSTERS[cid]
            for t in c_data["tracks"]:
                track_scores[t] += self.weights["academics"] / max(1, len(c_data["tracks"]))
            for d in c_data["degrees"]:
                degree_scores[d] += self.weights["academics"] / max(1, len(c_data["degrees"]))

        sop_kws = extract_sop_signals(candidate.sop)
        if sop_kws:
            for kw in sop_kws:
                kw_data = SOP_KEYWORDS[kw]
                for t in kw_data["tracks"]:
                    track_scores[t] += (self.weights["sop"] / len(sop_kws)) / max(1, len(kw_data["tracks"]))
                for d in kw_data["degrees"]:
                    degree_scores[d] += (self.weights["sop"] / len(sop_kws)) / max(1, len(kw_data["degrees"]))

        domains = []
        for exp in candidate.experience:
            domains.extend(classify_experience_domains(exp.description, exp.role))
        if not domains and int(sum(x.duration_years for x in candidate.experience)) > 0:
            # fallback domain check
            domains.extend(["clinical", "tech", "finance", "community", "policy"])
            domains = list(set(domains))
        else:
            domains = list(set(domains))
            
        if domains:
            for dom in domains:
                try:
                    dom_data = EXPERIENCE_MAPPING[dom]
                    for t in dom_data["tracks"]:
                        track_scores[t] += (self.weights["experience"] / len(domains)) / max(1, len(dom_data["tracks"]))
                    for d in dom_data["degrees"]:
                        degree_scores[d] += (self.weights["experience"] / len(domains)) / max(1, len(dom_data["degrees"]))
                except KeyError:
                    pass

        if candidate.strengths:
            for strength in candidate.strengths:
                s_lower = strength.lower()
                if s_lower in STRENGTH_MAP:
                    s_data = STRENGTH_MAP[s_lower]
                    for t in s_data["tracks"]:
                        track_scores[t] += (self.weights["strengths"] / len(candidate.strengths)) / max(1, len(s_data["tracks"]))
                    for d in s_data["degrees"]:
                        degree_scores[d] += (self.weights["strengths"] / len(candidate.strengths)) / max(1, len(s_data["degrees"]))

        sorted_tracks = sorted(track_scores.items(), key=lambda x: x[1], reverse=True)
        top_3_tracks = sorted_tracks[:3]

        sorted_degrees = sorted(degree_scores.items(), key=lambda x: x[1], reverse=True)
        top_degree = sorted_degrees[0] if sorted_degrees else ("MHA", 0)

        output_tracks = []
        for tid, score in top_3_tracks:
            track_rationale = self._generate_track_rationale(tid, clusters, sop_kws, domains)
            output_tracks.append({
                "track_name": TRACKS[tid],
                "rationale": track_rationale
            })

        degree_rationale = self._generate_degree_rationale(top_degree[0], clusters, sop_kws, domains)
        
        return {
            "top_career_tracks": output_tracks,
            "recommended_degree": {
                "degree": top_degree[0],
                "rationale": degree_rationale
            }
        }

    def _get_confidence(self, score: float) -> str:
        if score > 0.35:
            return "High"
        elif score > 0.15:
            return "Medium"
        return "Low"

    def _generate_track_rationale(self, tid: str, clusters: list, sop_kws: list, domains: list) -> str:
        parts = []
        if any(tid in SUBJECT_CLUSTERS[c]["tracks"] for c in clusters):
            parts.append("academic background")
        if any(tid in SOP_KEYWORDS[k]["tracks"] for k in sop_kws):
            parts.append("stated SOP goals")
        if any(tid in EXPERIENCE_MAPPING[d]["tracks"] for d in domains):
            parts.append("professional experience")
            
        if not parts:
            return "Recommended based on overall behavioral and indirect profile matches."
            
        if len(parts) > 1:
            return f"This recommendation is driven by strong alignment across your {', '.join(parts[:-1])}, and {parts[-1]}."
        elif len(parts) == 1:
            return f"This recommendation is driven significantly by your {parts[0]}."
            
        return "Strong profile match."

    def _generate_degree_rationale(self, did: str, clusters: list, sop_kws: list, domains: list) -> str:
        return f"Based on your synthesized profile, pursuing a {DEGREES[did]} offers the best strategic pathway."
