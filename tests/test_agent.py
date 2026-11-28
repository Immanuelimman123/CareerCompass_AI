import json
from agent import run_career_agent


def main():

    print("\n========== CAREERCOMPASS AI ==========")

    profile = {
        "skills": [
            "Python",
            "SQL",
            "HTML",
            "Prompt Engineering"
        ],
        "education": "Computer Science Engineering",
        "interests": "Artificial Intelligence",
        "experience": "Beginner",
        "hours_per_day": 2
    }

    print("\nExecuting LangGraph workflow...")
    print("Connecting to MCP tools and Gemini...\n")

    result = run_career_agent(profile)

    print("\n========== WORKFLOW TRACE ==========")

    for index, step in enumerate(
        result["workflow_trace"], 1
    ):
        print(f"{index}. {step}")

    print("\n========== CAREER RECOMMENDATIONS ==========")

    for role in result["recommendations"]:
        print(
            f"{role['role']} - "
            f"{role['match_percentage']}%"
        )

    print("\n========== SELECTED CAREER ==========")
    print(result["selected_role"])

    print("\nReason:")
    print(result["selection_reason"])

    print("\n========== SKILL GAP ANALYSIS ==========")
    print(json.dumps(result["skill_gap"], indent=2))

    print("\n========== LEARNING ROADMAP ==========")
    print(json.dumps(result["roadmap"], indent=2))

    print("\n========== AI CAREER REPORT ==========")
    print(result["final_report"])

    print("\n========== AGENT TEST COMPLETED ==========")


if __name__ == "__main__":
    main()