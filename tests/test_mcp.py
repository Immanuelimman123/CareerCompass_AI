
import asyncio
from mcp_client import get_mcp_tools


async def main():

    print("\n========== MCP SERVER TEST ==========")

    tools = await get_mcp_tools()

    print("\nAvailable MCP Tools:")

    for tool in tools:
        print("-", tool.name)

    tool_map = {
        tool.name: tool
        for tool in tools
    }

    print("\n========== SKILL ASSESSMENT ==========")

    assessment = await tool_map["assess_skills"].ainvoke({
        "skills": ["Python", "SQL", "HTML"],
        "education": "Computer Science",
        "interests": "Artificial Intelligence",
        "experience": "Beginner"
    })

    print(assessment)

    print("\n========== JOB ROLE SEARCH ==========")

    jobs = await tool_map["search_job_roles"].ainvoke({
        "skills": ["Python", "SQL", "HTML"],
        "interests": "Artificial Intelligence"
    })

    print(jobs)

    print("\n========== SKILL GAP ANALYSIS ==========")

    gaps = await tool_map["analyze_skill_gap"].ainvoke({
        "skills": ["Python", "SQL", "HTML"],
        "target_role": "Generative AI Engineer"
    })

    print(gaps)

    print("\n========== LEARNING ROADMAP ==========")

    roadmap = await tool_map["generate_roadmap"].ainvoke({
        "target_role": "Generative AI Engineer",
        "missing_skills": [
            "LLM",
            "Prompt Engineering",
            "RAG"
        ],
        "hours_per_day": 2
    })

    print(roadmap)

    print("\n========== MCP TEST COMPLETED ==========")


if __name__ == "__main__":
    asyncio.run(main())
