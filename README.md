# 📧 AI Outreach Campaign

An AI-powered outreach email generator built with **Python, Groq LLM, and Streamlit**. Upload lead data through a CSV file, generate personalized outreach emails using AI, review and edit them, and export campaign reports through an intuitive dashboard.

---

## 🚀 Features

- 📂 Upload lead data from CSV
- 🤖 Generate personalized outreach emails using Groq LLM
- ✏️ Review and edit AI-generated emails
- 💾 Save generated emails locally
- 📊 Campaign reporting and export
- 📈 Progress tracking during generation
- 🔄 Automatic retry mechanism for API failures
- 📝 Logging and error handling
- 🎨 Modern Streamlit dashboard

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core application |
| Streamlit | Interactive web dashboard |
| Groq API | AI email generation |
| Pandas | CSV processing |
| Python-dotenv | Environment variable management |

---

## 📂 Project Structure

```text
AI-Outreach-Campaign/
│
├── dashboard.py
├── app.py
├── config.py
├── csv_handler.py
├── email_generator.py
├── email_sender.py
├── campaign_report.py
├── logger.py
├── retry.py
│
├── data/
├── logs/
├── output/
│
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

---

## 📸 Screenshots

### Dashboard
<img width="1915" height="1078" alt="Screenshot 2026-07-24 233427" src="https://github.com/user-attachments/assets/591c1f59-77e5-4e9c-a8fd-a98527279c34" />


### Generated Emails

<img width="1912" height="1000" alt="Screenshot 2026-07-24 232441" src="https://github.com/user-attachments/assets/86650443-c5df-4769-a2db-5892423b6c8a" />


### Campaign Report

<img width="1672" height="940" alt="ChatGPT Image Jul 24, 2026, 11_28_27 PM" src="https://github.com/user-attachments/assets/6ece0f98-b9e9-4372-910c-f2a01e504cba" />

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/sudharsankarthi-ai/AI-Outreach-Campaign.git
cd AI-Outreach-Campaign
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
MODEL_NAME=llama-3.3-70b-versatile

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password

SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

DRY_RUN=True
```

Run the dashboard:

```bash
streamlit run dashboard.py
```

---

## 🎯 Future Improvements

- Gmail integration
- Multiple LLM support
- User authentication
- Campaign analytics dashboard
- PDF report export
- Database integration

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Sudharsan K**

MBA (Business Analytics) | B.Tech (Computer Science)

GitHub: https://github.com/sudharsankarthi-ai
