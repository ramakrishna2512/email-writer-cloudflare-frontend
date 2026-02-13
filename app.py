import streamlit as st
import requests

API_URL = "https://email-writer.vullagantiramakrishna.workers.dev/"

st.set_page_config(page_title="AI Email Writer", layout="centered")

st.title("📧 AI Email Writer")
st.write("Generate professional emails using Cloudflare AI")

prompt = st.text_area("Enter your request", height=150)

tone = st.selectbox(
    "Select tone",
    ["formal", "professional", "casual"]
)

sender = st.text_input("Sender name")
recipient = st.text_input("Recipient name")

if st.button("Generate Email"):
    if not prompt:
        st.warning("Please enter a prompt")
    else:
        with st.spinner("Generating email..."):
            try:
                response = requests.post(
                    API_URL,
                    json={
                        "prompt": prompt,
                        "tone": tone,
                        "sender": sender,
                        "recipient": recipient
                    }
                )

                data = response.json()

                if data.get("ok"):
                    st.success("Email Generated!")
                    st.text_area("Generated Email", data["email"], height=300)
                else:
                    st.error(data.get("error"))

            except Exception as e:
                st.error(str(e))
