# AI Data Analyst Agent

**An AI-powered data analysis assistant that transforms natural-language instructions into executable Python analytics workflows.**

Built using Python, Pandas, Ollama and Streamlit, this project demonstrates how a locally running Large Language Model can orchestrate deterministic Python tools to inspect, analyse, clean and visualise structured datasets.

> From asking questions about data to executing actual analytical operations.

---

## Overview

Traditional data analysis often requires users to know programming languages, libraries and analytical techniques.

This project explores a different approach: allowing users to communicate their analytical objectives in natural language while an AI agent selects and executes the appropriate Python tools.

The LLM handles intent interpretation and tool selection. Python and Pandas perform the actual data operations.

The application is designed around a local-first architecture, using Ollama for model inference without requiring paid external LLM APIs.

## Key Features

### Dataset Management
- CSV and Excel dataset ingestion.
- Dataset structure inspection.
- Column and data-type identification.
- Dataset previews.

### Exploratory Data Analysis
- Descriptive statistical summaries.
- Numerical column analysis.
- Categorical frequency analysis.
- Grouped aggregations.
- Correlation analysis.

### Data Quality and Cleaning
- Missing-value detection.
- Duplicate record identification.
- Median-based numerical missing-value handling.
- Non-destructive cleaned dataset exports.

### Data Visualisation
- Bar charts.
- Line charts.
- Scatter plots.
- Histograms.
- Automatically generated chart files.

### Agentic AI Capabilities
- Natural-language request interpretation.
- Dynamic tool selection.
- Python tool execution.
- Multi-step analytical workflows.
- Tool-result feedback.
- Conversational interaction.

---

## Architecture

```text
                  USER
                    |
                    v
             STREAMLIT UI
                    |
                    v
            AGENT ORCHESTRATOR
                    |
                    v
              LOCAL LLM
           (OLLAMA + QWEN)
                    |
                    v
              TOOL SELECTION
                    |
                    v
             PYTHON TOOL LAYER
                    |
       +------------+------------+
       |            |            |
       v            v            v
    PANDAS       CLEANING    VISUALISATION
       |            |            |
       +------------+------------+
                    |
                    v
             TOOL RESULTS
                    |
                    v
             FINAL RESPONSE
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Ollama | Local LLM inference |
| Qwen 2.5 | Language understanding and tool selection |
| Pandas | Data analysis and manipulation |
| Matplotlib | Data visualisation |
| Streamlit | Interactive application interface |
| OpenPyXL | Excel file support |
| Requests | Ollama API communication |

---

## Project Structure

```text
ai-data-analyst-agent/
│
├── data/
│   └── sales.csv
│
├── outputs/
│   ├── charts/
│   └── cleaned/
│
├── agent.py
├── analyst_tools.py
├── llm_client.py
├── config.py
├── app.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.12
- Ollama
- Git
- VS Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/ferno718/ai-data-analyst-agent.git
cd ai-data-analyst-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Download the local model

```bash
ollama pull qwen2.5:1.5b
```

### 6. Launch the application

```bash
streamlit run app.py
```

The application will generally be available at:

`http://localhost:8501`

---

## Example Analytical Requests

The agent is designed to support natural-language instructions such as:

**Dataset Inspection**

"Inspect the dataset and explain its columns."

**Data Quality**

"Identify missing values and duplicate records."

**Statistical Analysis**

"Generate a statistical summary of numerical columns."

**Business Intelligence**

"Rank products according to total quantity sold."

**Correlation Analysis**

"Identify correlations between numerical variables."

**Data Cleaning**

"Remove duplicate records and fill numerical missing values using medians."

**Visualisation**

"Generate a bar chart showing total quantity by product."

---

## Engineering Principles

This project follows several important AI engineering principles:

1. **Separation of responsibilities:** The LLM interprets instructions while deterministic Python functions perform calculations.
2. **Local-first inference:** Model inference is performed locally using Ollama.
3. **Controlled tool execution:** The agent can only access registered tools.
4. **Non-destructive processing:** Cleaning operations preserve the original dataset.
5. **Modular architecture:** Model communication, orchestration, configuration and analytics are separated.
6. **Error handling:** Tool failures are returned to the agent instead of being silently ignored.

---

## Current Limitations

- Model decisions can occasionally select inappropriate tools.
- Analytical claims require additional verification.
- Large datasets are subject to configured row limits.
- Conversation history is currently session-based.
- Authentication and multi-user isolation are not implemented.
- The project has not yet been validated for production deployment.

## Future Development

- SQL database connectivity.
- Advanced statistical and predictive analytics.
- RAG-based analytical documentation retrieval.
- LangGraph-based agent orchestration.
- MCP tool integration.
- Automated analytical report generation.
- Agent evaluation and observability.
- Cloud deployment.

---

## Learning Objectives

This project demonstrates practical exploration of:

- Agentic AI architecture.
- LLM application engineering.
- Tool calling and orchestration.
- Python-based data engineering.
- Exploratory data analysis.
- Local LLM deployment.
- Interactive AI application development.

---

## Author

**GitHub:** [@ferno718](https://github.com/ferno718)

---

*An educational AI engineering project exploring the intersection of Agentic AI, data analytics and local LLM applications.*