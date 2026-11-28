
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("CareerCompass AI")

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "job_roles.json"


# Load career dataset
def load_jobs():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


# Normalize skills
def normalize(value):
    return value.strip().lower()


# ==========================================
# TOOL 1: SKILL ASSESSMENT
# ==========================================

@mcp.tool()
def assess_skills(
    skills: list[str],
    education: str,
    interests: str,
    experience: str
) -> dict:
    """Assess a student's existing skills and career profile."""

    cleaned_skills = list(dict.fromkeys(
        normalize(skill)
        for skill in skills
        if skill.strip()
    ))

    return {
        "education": education,
        "interests": interests,
        "experience": experience,
        "skills": cleaned_skills,
        "total_skills": len(cleaned_skills)
    }


# ==========================================
# TOOL 2: JOB ROLE SEARCH
# ==========================================

@mcp.tool()
def search_job_roles(
    skills: list[str],
    interests: str = ""
) -> dict:
    """Search and rank suitable career roles using student skills."""

    jobs = load_jobs()

    student_skills = {
        normalize(skill) for skill in skills
    }

    results = []

    for job in jobs:

        required_skills = {
            normalize(skill)
            for skill in job["skills"]
        }

        matched_skills = student_skills & required_skills

        match_percentage = round(
            len(matched_skills) / len(required_skills) * 100,
            2
        )

        interest_match = bool(
            interests.strip()
            and normalize(interests) in normalize(
                job["role"] + " " + job["domain"]
            )
        )

        results.append({
            "role": job["role"],
            "domain": job["domain"],
            "description": job["description"],
            "match_percentage": match_percentage,
            "interest_match": interest_match,
            "matched_skills": sorted(matched_skills),
            "required_skills": job["skills"]
        })

    results.sort(
    key=lambda job: (
        job["match_percentage"]
        + (30 if job["interest_match"] else 0)
    ),
    reverse=True
)

    return {
        "total_roles_analyzed": len(jobs),
        "recommended_roles": results[:5]
    }


# ==========================================
# TOOL 3: SKILL GAP ANALYZER
# ==========================================

@mcp.tool()
def analyze_skill_gap(
    skills: list[str],
    target_role: str
) -> dict:
    """Compare student skills with a target career role."""

    jobs = load_jobs()

    selected_job = next(
        (
            job for job in jobs
            if normalize(job["role"]) == normalize(target_role)
        ),
        None
    )

    if selected_job is None:
        return {
            "error": "Career role not found"
        }

    student_skills = {
        normalize(skill) for skill in skills
    }

    matched = [
        skill for skill in selected_job["skills"]
        if normalize(skill) in student_skills
    ]

    missing = [
        skill for skill in selected_job["skills"]
        if normalize(skill) not in student_skills
    ]

    total = len(selected_job["skills"])

    return {
        "target_role": selected_job["role"],
        "required_skills": selected_job["skills"],
        "matched_skills": matched,
        "missing_skills": missing,
        "match_percentage": round(
            len(matched) / total * 100, 2
        ),
        "gap_percentage": round(
            len(missing) / total * 100, 2
        )
    }


# ==========================================
# TOOL 4: LEARNING ROADMAP GENERATOR
# ==========================================

@mcp.tool()
def generate_roadmap(
    target_role: str,
    missing_skills: list[str],
    hours_per_day: int = 2
) -> dict:
    """Generate a structured learning roadmap for missing skills."""

    if hours_per_day < 1 or hours_per_day > 12:
        return {
            "error": "Learning hours must be between 1 and 12"
        }

    roadmap = []
    current_week = 1

    for skill in missing_skills:

        weeks = max(1, (14 + 7 * hours_per_day - 1)
                    // (7 * hours_per_day))

        roadmap.append({
            "week": (
                str(current_week)
                if weeks == 1
                else f"{current_week}-{current_week + weeks - 1}"
            ),
            "skill": skill,
            "objective": f"Learn the fundamentals of {skill}",
            "activities": [
                f"Study core concepts of {skill}",
                f"Practice hands-on exercises using {skill}",
                f"Build a mini project using {skill}"
            ],
            "estimated_hours": weeks * 7 * hours_per_day
        })

        current_week += weeks

    roadmap.append({
        "week": str(current_week),
        "skill": "Portfolio Project",
        "objective": f"Build a project relevant to {target_role}",
        "activities": [
            "Combine learned skills",
            "Build a practical application",
            "Document the project on GitHub",
            "Prepare for technical interviews"
        ],
        "estimated_hours": 7 * hours_per_day
    })

    return {
        "target_role": target_role,
        "hours_per_day": hours_per_day,
        "total_weeks": current_week,
        "roadmap": roadmap
    }


# ==========================================
# START MCP SERVER
# ==========================================

if __name__ == "__main__":
    mcp.run(transport="stdio")
