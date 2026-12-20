# LIFE-RIPPLE

### AI-Powered Financial Awareness and Risk Monitoring Platform

LIFE-RIPPLE is an AI-powered financial awareness platform designed to help users understand their budgets, plan future financial goals, monitor financial risks, and receive AI-generated financial insights.

## Features

- **Dashboard:** Overview of financial information.
- **Budget Planner:** Calculate savings and savings percentage.
- **Future Goals:** Estimate timelines for financial goals.
- **Risk Monitor:** Simulate the impact of increasing expenses.
- **AI Financial Advisor:** Generate financial explanations using Groq AI.

## Technology Stack

- Python
- Streamlit
- Groq AI
- Pandas
- Plotly
- SQLite (planned)

## Project Structure

```text
LIFE-RIPPLE/
├── life_ripple/
│   ├── __init__.py
│   ├── app.py
│   ├── ai_advisor.py
│   ├── budget.py
│   ├── goals.py
│   ├── risk_monitor.py
│   └── validation.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run life_ripple/app.py
```

## AI Integration

The AI Financial Advisor uses the Groq API to generate financial explanations.

Configure your Groq API key securely using an environment variable named `GROQ_API_KEY`.

## Disclaimer

LIFE-RIPPLE provides financial awareness and educational insights. Its risk monitoring uses user-defined assumptions and does not provide verified financial predictions or professional financial advice.

## Development Status

Core backend modules and the Streamlit application have been created. Additional integrations and features are under development.

---

Developed for the LIFE-RIPPLE Hackathon Project.