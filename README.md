# MACE: Material Audit Cost Engine 

**MACE** is an Agentic AI application designed to automate "Material-Only" cost estimation for road safety interventions. By orchestrating a team of specialized AI agents, MACE extracts technical specifications from IRC Standards, calculates precise quantities using deterministic Python scripts, and fetches real-time material rates from CPWD and GeM databases.
Developed to solve problem stated in NATIONAL ROAD SAFETY HACKATHON 2025 under the problem statement--1.1. DEVELOPMENT OF ESTiMATOR TOOL FOR INTERVENTiON
Estimate material costs for road safety interventions recommended in reports, by automatically extracting keyword/ specifications from IRC standards and current price of the intervention that are available in open source.
---

## 🚀 Features

* **Agentic Workflow:** A Supervisor Agent manages specialized sub-agents for Specs, Pricing, Market Research, and Calculation.
* **"Code-Over-Text" Architecture:** Eliminates LLM hallucination by generating and executing Python scripts for all mathematical calculations.
* **Material-Only Filtering:** Automatically strips labor, installation, and overhead costs to provide a pure material audit benchmark.
* **Multi-Source Pricing:**
    * **Static:** Queries CPWD Analysis of Rates (SQL Database).
    * **Dynamic:** Scrapes the GeM Portal for live market rates via Selenium.
* **Smart Caching:** Caches generated calculation scripts for 30 days to reduce latency and API costs.
* **GovTech Compliant:** Built with data localization and source citation (IRC Clauses) in mind.

---

## 🛠️ Tech Stack

* **Orchestration:** LangGraph, LangChain
* **LLM Engine:** Google Gemini (gemini-1.5-flash)
* **Database:** PostgreSQL (Rates), Pinecone (Vector Store/IRC Specs)
* **OCR & Parsing:** LlamaParse (PDF Table Extraction)
* **Web Scraping:** Selenium (GeM Portal)
* **Frontend:** Streamlit
* **Language:** Python 3.12.5

---

## 📂 Project Structure

```text
MACE_Project/
├── app.py                   # 🚀 Streamlit Dashboard Entry Point
├── requirements.txt         # Python Dependencies
├── src/
│   ├── agents/              # LangGraph Agent Definitions
│   │   ├── supervisor.py    # Router/Manager
│   │   ├── calculator.py    # Code Gen & Execution
│   │   ├── spec_agent.py    # IRC Standards Retriever
│   │   └── ...
│   ├── tools/               # Deterministic Tools
│   │   ├── ocr_engine.py    # LlamaParse Logic
│   │   ├── sandbox.py       # Safe Code Execution
│   │   └── selenium_bot.py  # GeM Scraper
│   ├── database/            # DB Connectors & Schema
│   └── utils/               # Helpers (PDF processing, Logging)
└── assets/                  # Local storage for reports/outputs
```
**Getting Started**
Prerequisites
Python 3.12+
PostgreSQL installed locally
Google Gemini API Key
LlamaCloud API Key

**Configure Environment Variables Create a .env file in the root directory:**
GOOGLE_API_KEY="your_gemini_key"
LLAMA_CLOUD_API_KEY="your_llama_key"
POSTGRES_DB_URL="postgresql://postgres:password@localhost:5432/mace_db"

**Initialize Database Run the setup script to create tables and seed dummy data:**
python src/database/schema_setup.py

**How It Works (The Architecture)**

Input: User uploads a Road Safety Audit Report (PDF).
Extraction: LlamaParse extracts the interventions (e.g., "Speed Hump at Km 4").
Orchestration: The Supervisor Agent delegates tasks:
              Spec Agent looks up IRC:99 standards.
              Calculator Agent generates a Python script to calculate volume ($V = 2/3 \times W \times H$).
              Price Agent queries the SQL DB for CPWD rates.
Output: A secure, citations-backed Cost Estimate Sheet is generated.
