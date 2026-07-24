from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME
from retry import retry

client = Groq(api_key=GROQ_API_KEY)


@retry(max_attempts=3, delay=2)
def generate_email(lead):
    prompt = f"""

You are a professional B2B sales representative.

Write a personalized cold outreach email.

Lead Information:
Name: {lead['Name']}
Company: {lead['Company']}
Industry: {lead['Industry']}

Requirements:
- Write an engaging subject line.
- Keep the email under 150 words.
- Make it professional and friendly.
- Mention the company and industry.
- End with a call-to-action.

Return ONLY in this format:

Subject: <subject>

Body:
<email body>
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
    )

    content = response.choices[0].message.content.strip()

    subject = ""
    body = ""

    if "Body:" in content:
        parts = content.split("Body:", 1)
        subject = parts[0].replace("Subject:", "").strip()
        body = parts[1].strip()
    else:
        body = content

    return subject, body