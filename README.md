# 📧 AI Outreach Campaign

An AI-powered outreach email generator that creates personalized emails from CSV lead data using the Groq LLM API. The application features an interactive Streamlit dashboard for generating, reviewing, editing, and exporting outreach campaigns.

---

## ✨ Features

- Upload lead data via CSV
- Generate personalized outreach emails with Groq LLM
- Edit AI-generated emails before sending
- Save generated emails
- Campaign reporting
- Progress tracking
- Retry mechanism for API failures
- Logging and error handling
- Modern Streamlit dashboard

---

## 🛠 Tech Stack

- Python
- Streamlit
- Groq API
- Pandas
- Python-dotenv

---

## 📂 Project Structure

```text
AI-Outreach-Campaign/
├── dashboard.py
├── app.py
├── config.py
├── csv_handler.py
├── email_generator.py
├── email_sender.py
├── campaign_report.py
├── logger.py
├── retry.py
├── data/
├── output/
├── logs/
└── README.md
