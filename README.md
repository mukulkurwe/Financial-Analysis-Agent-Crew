#  AI Financial Analysis Agent Crew

An end-to-end **multi-agent AI system** that collaborates to generate professional stock analysis reports using real-time data, sentiment analysis, and LLM-powered insights.

---

##  Project Overview

This project simulates a **real-world financial analyst workflow** using multiple AI agents:

User → Orchestrator → Agents → Data + News + Sentiment → Charts → Report → PDF

---

##  Agent Architecture

### 🔹 Market Researcher Agent
- Fetches latest financial news  
- Performs sentiment analysis  
- Provides market context  

### 🔹 Data Analyst Agent
- Fetches stock data using Yahoo Finance  
- Calculates KPIs (returns, volatility, etc.)  
- Generates interactive charts (Plotly)  

### 🔹 Report Writer Agent
- Uses Gemini AI  
- Generates professional financial analysis  
- Provides insights & recommendations  

---

##  Tech Stack

- Python  
- Streamlit  
- Plotly  
- Yahoo Finance API  
- Google Gemini  
- VADER Sentiment  
- FPDF  

---

##  Project Structure

financial-agent-crew/
│
├── agents/
├── tools/
├── orchestrator/
├── ui/
├── charts/
├── reports/
├── logs/
├── config/
└── requirements.txt

---

##  Features

✔ Multi-agent collaboration  
✔ Real-time stock data analysis  
✔ News-based sentiment insights  
✔ Interactive Plotly charts  
✔ AI-generated financial reports  
✔ Downloadable PDF reports  

---

##  Installation

```bash
git clone https://github.com/your-username/financial-agent-crew.git

cd financial-agent-crew

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

---

##  Run Application

```bash
streamlit run ui/app.py
```

---

##  Future Improvements

- Add technical indicators (RSI, MACD)  
- Add more agents (Risk Analyst, Portfolio Advisor)  
- Deploy on AWS / Docker  

---

##  Contributing

Feel free to fork the repo and contribute improvements!

---

##  Connect

If you found this project useful, feel free to connect and collaborate!
