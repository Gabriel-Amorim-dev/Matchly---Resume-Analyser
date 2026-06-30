from dataclasses import dataclass, field

@dataclass
class ResumeAnalysis:
    skills_matched: list[str]       = field(default_factory=list)
    missing_keywords: list[str]     = field(default_factory=list)
    strengths: list[str]            = field(default_factory=list)
    weaknesses: list[str]           = field(default_factory=list)
    suggested_professional_summary: str = ""
    rewritten_bullet_points: list[str]  = field(default_factory=list)
    overall_improvement_suggestions: str = ""
    error: str | None               = None

    @classmethod
    def from_dict(cls, data: dict) -> "ResumeAnalysis":
        if "error" in data:
            return cls(error=data["error"])
        return cls(
            skills_matched=data.get("skills_matched", []),
            missing_keywords=data.get("missing_keywords", []),
            strengths=data.get("strengths", []),
            weaknesses=data.get("weaknesses", []),
            suggested_professional_summary=data.get("suggested_professional_summary", ""),
            rewritten_bullet_points=data.get("rewritten_bullet_points", []),
            overall_improvement_suggestions=data.get("overall_improvement_suggestions", ""),
        )