# 🔬 ResearchFlow AI – Multi-Agent AI Research System

ResearchFlow AI is an AI-powered multi-agent research application that automates the research process through four specialized AI agents. Built using Python, LangChain, Groq, Tavily and Streamlit, it transforms a research topic into a structured report through web search, content extraction, AI writing and critical evaluation.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-red)
![LangChain](https://img.shields.io/badge/LangChain-Agents-green)
![Groq](https://img.shields.io/badge/LLM-Groq-orange)

## 🌐 Live Demo 🚀: [Click here to launch ResearchFlow AI](https://research-flowai.streamlit.app)


## 🚀 Key Features

- **Search Agent:** Retrieves relevant and recent web information using Tavily.
- **Reader Agent:** Extracts and processes website content using web scraping.
- **Writer Chain:** Generates structured research reports using large language models.
- **Critic Chain:** Evaluates generated reports, identifies strengths and suggests improvements.
- **Interactive UI:** Provides a Streamlit dashboard to initiate research and view agent outputs.
- **Automated Pipeline:** Connects all four stages into a single research workflow.

## 🏗️ System Architecture

The application follows a sequential multi-agent workflow:

1. User submits a research topic.
2. Search Agent retrieves relevant web sources.
3. Reader Agent selects and scrapes relevant content.
4. Writer Chain generates a structured research report.
5. Critic Chain reviews and scores the generated report.
6. The application displays the research results and feedback.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Agent Framework | LangChain, LangGraph |
| LLM Integration | Groq, ChatGroq |
| Web Search | Tavily API |
| Web Scraping | Requests, BeautifulSoup |
| Prompt Engineering | LangChain Prompt Templates |
| Environment Management | Python Dotenv |

## 📁 Project Structure

```text
ResearchFlow-AI/
│
├── app.py
├── agents.py
├── pipeline.py
├── tools.py
├── requirements.txt
├── .gitignore
│
├── assets/
│   ├── search_agent.png
│   ├── reader_agent.png
│   ├── writer_chain.png
│   └── critic_chain.png
│
└── .streamlit/
    └── config.toml
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AnveshaBhukta/ResearchFlow-AI.git
cd ResearchFlow-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Obtain API keys from:

- Groq: https://console.groq.com/
- Tavily: https://app.tavily.com/

Never upload your `.env` file or expose your API keys publicly.

### 5. Run the application

```bash
streamlit run app.py
```

## 🎯 Skills Demonstrated

- Multi-Agent AI Systems
- Large Language Model Integration
- Agentic Workflows
- Prompt Engineering
- API Integration
- Web Scraping and Information Retrieval
- Sequential Pipeline Development
- Interactive Application Development
- Python Programming


## 📸 Project Screenshots

### 1. Dashboard
![Dashboard](screenshots/dashboard.png)

### 2. Key Findings
![Key Findings](screenshots/key-findings.png)

### 3. Agents Completed
![Agents Completed](screenshots/agents-completed.png)

### 4. Conclusion and Sources
![Conclusion and Sources](screenshots/conclusion-sources.png)

### 5. Final Research Report
![Final Report](screenshots/final-report.png)


## 🔮 Future Improvements

- Source citation and reference verification.
- Improved research quality evaluation.
- More advanced agent coordination.
- Research history and report export.
- Enhanced error handling and retry mechanisms.

## 👩‍💻 Author

**Anvesha Bhukta**

B.Tech Graduate – Computer Science Engineering (Data Science)

[GitHub](https://github.com/AnveshaBhukta)

---

*ResearchFlow AI – Turning research topics into structured insights through collaborative AI agents.*
