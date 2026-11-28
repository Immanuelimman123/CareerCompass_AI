
# CareerCompass AI

### Agentic AI-Powered Career Guidance and Skill Development Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge)
![MCP](https://img.shields.io/badge/MCP-Model_Context_Protocol-6366F1?style=for-the-badge)
![Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

---

## Project Overview

CareerCompass AI is an intelligent career guidance and skill development platform that helps students and aspiring professionals discover suitable career paths, identify skill gaps, and generate personalized learning roadmaps.

The platform integrates Agentic AI, Model Context Protocol (MCP), LangGraph, and Google Gemini to deliver structured, tool-driven career guidance through a stateful AI workflow.

Unlike conventional AI chatbots, CareerCompass AI combines deterministic skill analysis with AI-assisted decision-making and conditional workflow execution.

---

## Key Features

### Intelligent Skill Assessment

- Technical skill assessment based on user profiles
- Educational background and experience analysis
- Career interest identification
- Skill normalization and duplicate removal

### Career Role Recommendation

- Explore 15 predefined technology career roles
- Skill-based career matching
- Interest-based recommendation ranking
- AI-assisted career selection

### Skill Gap Analysis

- Identification of existing and missing skills
- Skill match percentage calculation
- Skill gap percentage calculation
- Visual competency comparison

### Personalized Learning Roadmap

- Structured weekly learning plans
- Personalized daily learning commitments
- Practical exercises and mini-project recommendations
- Portfolio project preparation
- Estimated learning duration

### Agentic AI Workflow

- LangGraph-based workflow orchestration
- Shared state management
- Conditional routing
- Gemini-powered career selection
- AI-generated professional career reports
- Fallback mechanisms
- Workflow execution trace

### MCP Integration

- Custom FastMCP server
- Dynamic tool discovery
- Standardized tool invocation
- STDIO-based client-server communication
- Four modular career guidance tools

### User Management

- User registration and authentication
- Secure password hashing using bcrypt
- Personalized dashboard
- Assessment history
- User-specific assessment access
- Downloadable career reports

---

## System Architecture

```mermaid
flowchart TD
    A[Streamlit User Interface] --> B[LangGraph StateGraph]

    B --> C[Skill Assessment]
    C --> D[Career Role Search]
    D --> E[Gemini Career Advisor]
    E --> F[Skill Gap Analysis]

    F --> G{Missing Skills?}

    G -->|Yes| H[Learning Roadmap]
    G -->|No| I[Portfolio Roadmap]

    H --> J[Gemini Report Generation]
    I --> J

    J --> K[Personalized Career Results]
    K --> L[SQLite Assessment History]

    C -.-> M[MCP Client]
    D -.-> M
    F -.-> M
    H -.-> M
    I -.-> M

    M <-->|STDIO| N[FastMCP Server]
    N --> O[Career JSON Dataset]
```

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| LangGraph | Stateful AI workflow orchestration |
| LangChain | LLM and tool integration |
| Google Gemini | AI reasoning and report generation |
| MCP | Standardized tool communication |
| FastMCP | Custom MCP server development |
| LangChain MCP Adapters | MCP client integration |
| SQLite | User and assessment storage |
| bcrypt | Password hashing |
| JSON | Structured career dataset |
| python-dotenv | Environment variable management |

---

## MCP Server Implementation

CareerCompass AI implements a custom local MCP server using FastMCP from the official Python MCP SDK.

The MCP server exposes four tools:

| MCP Tool | Description |
|---|---|
| `assess_skills` | Normalizes and assesses user skills |
| `search_job_roles` | Retrieves and ranks suitable career roles |
| `analyze_skill_gap` | Identifies matched and missing skills |
| `generate_roadmap` | Creates structured learning plans |

### MCP Communication

```mermaid
flowchart TD
    A[LangGraph Agent] <--> B[MultiServerMCPClient]
    B <-->|STDIO Transport| C[FastMCP Server]

    C --> D[Skill Assessment Tool]
    C --> E[Career Search Tool]
    C --> F[Skill Gap Analyzer]
    C --> G[Roadmap Generator]

    E --> H[Career JSON Dataset]
    F --> H
```

The MCP client automatically launches the server as a subprocess, discovers its registered tools, and invokes them asynchronously.

---

## LangGraph Workflow

The application uses a shared CareerState to maintain user inputs, intermediate results, and final outputs.

The workflow consists of seven functional nodes:

1. Skill Assessment
2. Career Search
3. Career Advisor
4. Skill Gap Analysis
5. Learning Roadmap
6. Portfolio Roadmap
7. Career Report Generation

### Conditional Routing

- If missing skills exist, the system generates a learning roadmap.
- If all listed required skills are matched, the system generates a portfolio development roadmap.

Gemini provides AI-assisted career selection and report generation, while LangGraph controls the execution flow and MCP tool invocation.

---

## Skill Matching Algorithm

Skill matching is calculated programmatically rather than generated by the language model.

**Skill Match Percentage:**

$$
SkillMatch = \frac{MatchedSkills}{RequiredSkills} \times 100
$$

**Skill Gap Percentage:**

$$
SkillGap = 100 - SkillMatch
$$

Career recommendations also use an interest-based ranking bonus of 30 points.

The ranking bonus influences recommendation order without changing the actual skill match percentage.

---

## Supported Career Roles

The application contains a mock dataset of 15 technology career roles:

| Career Role | Domain |
|---|---|
| Python Developer | Software Development |
| Frontend Developer | Web Development |
| Backend Developer | Web Development |
| Full Stack Developer | Web Development |
| Data Analyst | Data Science |
| Data Scientist | Data Science |
| Machine Learning Engineer | Artificial Intelligence |
| Generative AI Engineer | Artificial Intelligence |
| Agentic AI Engineer | Artificial Intelligence |
| Cloud Engineer | Cloud Computing |
| DevOps Engineer | Cloud Computing |
| Cybersecurity Analyst | Cybersecurity |
| Java Developer | Software Development |
| Software Test Engineer | Software Testing |
| Data Engineer | Data Science |

---

## Project Structure

```text
CareerCompass_AI/
│
├── app.py
├── agent.py
├── config.py
├── database.py
├── mcp_server.py
├── mcp_client.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── job_roles.json
│
└── tests/
    ├── test_agent.py
    ├── test_mcp.py
    └── test_database.py
```

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Immanuelimman123/CareerCompass_AI.git
cd CareerCompass_AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows:

```cmd
venv\Scripts\activate
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Obtain a Gemini API key from Google AI Studio.

Use a Gemini model available to your API account.

### 6. Initialize the Database

```bash
python database.py
```

### 7. Run the Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

---

## Testing

### MCP Server and Tool Testing

```bash
python -m tests.test_mcp
```

### LangGraph Agent Testing

```bash
python -m tests.test_agent
```

### Database and Authentication Testing

```bash
python -m tests.test_database
```

Successfully demonstrated:

- MCP tool discovery and invocation
- Career recommendation ranking
- Skill gap analysis
- Learning roadmap generation
- Gemini career selection
- LangGraph conditional routing
- AI report generation
- User registration and login
- Assessment history persistence
- User-specific assessment access control

---

## Application Screens

- Login and Registration
- Personalized Career Dashboard
- Career Assessment
- Career Recommendations
- Skill Gap Analysis
- Learning Roadmap
- AI Career Guidance Report
- Agent Workflow Visualization
- Assessment History

---

## Security Features

- bcrypt password hashing
- Parameterized SQL queries
- User-specific assessment access
- Environment-based API key configuration
- Sensitive file exclusion using `.gitignore`
- Session-based authentication

---

## Current Limitations

- Career recommendations are based on a mock dataset rather than live job vacancies.
- Skill assessment uses self-reported technical skills.
- Learning durations are estimated.
- Gemini-powered operations require internet access.
- Authentication is designed for a functional prototype rather than production deployment.

---

## Future Enhancements

- Real-time job market API integration
- AI-powered resume analysis
- Automated technical proficiency assessments
- Personalized course recommendations
- Learning progress tracking
- Interview preparation assistant
- Career market trend analysis
- Cloud database integration

---

## Author

**Immanuel S**

Technical Educator | AI & Software Development Enthusiast

GitHub: [Immanuelimman123](https://github.com/Immanuelimman123)

---

## Project Status

Developed, tested, and successfully demonstrated as an Agentic AI career guidance application.

---

### CareerCompass AI

**Discover your direction. Develop your potential. Build your future.**
