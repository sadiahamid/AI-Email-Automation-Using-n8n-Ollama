# AI Email Automation

An AI-powered email automation system that generates professional email replies using Python, n8n, and Ollama.

## Features
- Python-based input form
- Automated workflow using n8n
- AI-generated email replies using Qwen 2.5:3B
- Automatic email delivery through SMTP

## Technologies
- Python
- n8n
- Ollama
- Qwen 2.5:3B
- SMTP
- REST API & Webhooks

## Workflow
1. User submits details through the Python form.
2. n8n receives data through a webhook.
3. Ollama generates a professional email reply.
4. SMTP automatically sends the generated email.

## Requirements
- Python
- n8n
- Ollama
- Qwen 2.5:3B model
- Gmail SMTP configuration

## Setup

1. Install Ollama and download the model:

   `ollama pull qwen2.5:3b`

2. Start Ollama.
3. Install and run n8n.
4. Import `email_automation.json` into n8n.
5. Configure Gmail SMTP credentials.
6. Run the Python form and submit your details.

## Note
Make sure Ollama and n8n are running before submitting the form. Configure your own SMTP credentials before sending emails.
