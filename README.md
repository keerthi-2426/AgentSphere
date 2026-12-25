# AgentSphere – Multi-Agent AI Orchestration System

An AI-powered multi-agent orchestration platform that coordinates specialized AI agents to research topics, analyze information, verify findings, and generate structured reports with human approval.

## 🚀 Project Overview

AgentSphere is designed to automate complex research and report-generation workflows using multiple specialized AI agents.

Instead of relying on a single AI model to complete every task, AgentSphere distributes responsibilities across different agents coordinated through LangGraph.

The system supports verification, feedback-based revisions, and human-in-the-loop approval before producing the final report.

## ✨ Key Features

- **Multi-Agent Architecture:** Specialized agents handle different stages of the workflow.
- **Research Automation:** Collects relevant information for a given topic.
- **AI-Powered Analysis:** Analyzes research findings and generates insights.
- **Verification:** Evaluates whether generated findings are supported.
- **Report Generation:** Produces structured reports.
- **Quality Improvement:** Supports report improvement and quality evaluation.
- **Human-in-the-Loop:** Allows human review and approval.
- **Feedback-Based Revision:** Supports sending feedback for further improvements.
- **Workflow Orchestration:** Uses LangGraph to coordinate agent execution.
- **Checkpointing:** Uses SQLite-based checkpoint persistence.
-   Tavily Search API – Web search and information retrieval

## 🏗️ System Architecture

The system contains the following specialized agents:

| Agent | Responsibility |
|---|---|
| Research Agent | Researches the requested topic |
| Analysis Agent | Analyzes collected information |
| Verification Agent | Checks whether findings are supported |
| Report Writer Agent | Generates structured reports |
| Report Improvement Agent | Improves reports based on feedback |
| Report Quality Agent | Evaluates report quality |

## 🔄 Workflow

1. User submits a research topic.
2. Research Agent gathers relevant information.
3. Analysis Agent processes the research findings.
4. Verification Agent checks the generated findings.
5. The workflow determines whether revisions are required.
6. Report Writer Agent generates the report.
7. Human approval is requested.
8. Feedback can be used to improve the report.
9. The approved report is returned as the final output.

## 🛠️ Technology Stack

**Backend**
- Python
- LangGraph
- LangChain
- Google Gemini

**Frontend**
- React
- Vite
- JavaScript
- CSS

**Database / Persistence**
- SQLite
- LangGraph Checkpointing

**Development Tools**
- Git
- GitHub
- VS Code

## 📁 Project Structure

```text
MultiAgent/
│
├── backend/
│   ├── agentsphere/
│   │   ├── agents/
│   │   ├── llm/
│   │   └── orchestrator/
│   ├── api_server.py
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/keerthi-2426/AgentSphere.git
cd AgentSphere
```

### 2. Backend setup

```bash
cd backend
python -m venv venv
```

Activate the environment on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Environment configuration

Create a `.env` file inside the backend directory and configure the required API credentials.

```env
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never upload your actual API keys to GitHub.

### 4. Frontend setup

```bash
cd frontend
npm install
npm run dev
```

## 🎯 Project Objective

The main objective of AgentSphere is to demonstrate how multiple AI agents can collaborate through an orchestrated workflow to perform complex tasks with verification, iterative improvement, and human supervision.

## 👩‍💻 Developer

**Keerthiga**

B.Tech – Artificial Intelligence and Data Science

GitHub: https://github.com/keerthi-2426

---

*AgentSphere – Intelligent collaboration between AI agents.*