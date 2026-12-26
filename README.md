# AI Email Automation

An AI-powered email automation system that generates and sends professional email replies using Python, n8n, Ollama, and SMTP.

## Features
- Python-based Streamlit form
- Automated workflow using n8n
- AI-generated replies using Qwen 2.5:3B
- Automatic email delivery through SMTP

## Technologies
- Python & Streamlit
- n8n
- Ollama
- Qwen 2.5:3B
- SMTP
- REST API & Webhooks

## Workflow
1. User submits name, email, subject, and message through the Python form.
2. n8n receives the submitted data through a webhook.
3. Ollama generates a professional email reply.
4. SMTP sends the generated reply to the user's email address.

## Project Structure

```text
AI-Email-Automation/
│
├── form.py
├── n8n_workflow.json
├── start_all.bat
└── README.md
```

## Requirements
- Python
- Streamlit
- n8n
- Ollama
- Qwen 2.5:3B model
- Gmail SMTP credentials

## Setup & Run

1. Install the required tools: Python, Streamlit, n8n, and Ollama.
2. Download the Ollama model:

   ```bash
   ollama pull qwen2.5:3b
   ```

3. Import `n8n_workflow.json` into n8n.
4. Configure the Gmail SMTP credentials in n8n.
5. Make sure the n8n webhook URL in `form.py` matches your running n8n instance.
6. Update the Ollama models directory in `start_all.bat` if needed.
7. Run `start_all.bat` on Windows.

Keep Ollama, n8n, and Streamlit running while using the application.

## Note
- The project is configured for local Ollama execution.
- SMTP credentials must be configured before sending emails.
- Never share passwords or private credentials in the repository.
