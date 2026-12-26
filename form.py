import re
import requests
import streamlit as st

st.set_page_config(page_title="Contact Form", page_icon="📧")

WEBHOOK_URL = "http://localhost:5678/webhook/form-submit"

st.title("📧 Contact Form")
st.caption("Fill this form. An AI-generated reply will be sent to your email.")

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

with st.form("contact_form"):
    name = st.text_input("Full Name *")
    email = st.text_input("Email *")
    subject = st.text_input("Subject *")
    message = st.text_area("Message *", height=150)
    submitted = st.form_submit_button("Submit")

if submitted:
    if not (name.strip() and email.strip() and subject.strip() and message.strip()):
        st.error("Please fill all required fields.")
    elif not EMAIL_RE.match(email.strip()):
        st.error("Please enter a valid email address.")
    else:
        payload = {
            "name": name.strip(),
            "email": email.strip(),
            "subject": subject.strip(),
            "message": message.strip(),
        }
        try:
            with st.spinner("Generating reply and sending email... (can take 1-3 minutes)"):
                r = requests.post(WEBHOOK_URL, json=payload, timeout=300)
            if r.ok:
                st.success(f"Done! A reply has been sent to {payload['email']}.")
            else:
                st.error(f"n8n returned error {r.status_code}: {r.text[:300]}")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to n8n. Is it running on localhost:5678?")
        except requests.exceptions.Timeout:
            st.error("Request timed out. The model may be slow.")
        except Exception as e:
            st.error(f"Unexpected error: {e}")