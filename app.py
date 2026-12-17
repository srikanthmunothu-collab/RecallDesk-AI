
import streamlit as st
import requests

st.set_page_config(
    page_title="RecallDesk AI",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ RecallDesk AI")
st.subheader("AI-Powered E-commerce Customer Support")

st.info("Your AI support assistant is ready!")

api_key = st.secrets.get("GROQ_API_KEY", "")

customer_id = st.text_input("Customer ID")

complaint = st.text_area(
    "Describe your problem",
    placeholder="Example: My order has not arrived yet."
)

if st.button("Submit Complaint"):

    if not customer_id.strip() or not complaint.strip():
        st.warning("Please enter your Customer ID and complaint.")

    elif not api_key:
        st.error("Groq API key is missing. Check Streamlit Secrets.")

    else:
        with st.spinner("AI is preparing your response..."):

            try:
                response = requests.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": "llama-3.3-70b-versatile",
                        "messages": [
                            {
                                "role": "system",
                                "content": (
                                    "You are RecallDesk AI, a helpful "
                                    "e-commerce customer support assistant. "
                                    "Understand customer complaints and "
                                    "provide polite, clear solutions. "
                                    "Never claim an order was changed or "
                                    "refunded unless verified."
                                )
                            },
                            {
                                "role": "user",
                                "content": (
                                    f"Customer ID: {customer_id}\n"
                                    f"Complaint: {complaint}"
                                )
                            }
                        ],
                        "temperature": 0.5,
                        "max_tokens": 500
                    },
                    timeout=30
                )

                response.raise_for_status()
                answer = response.json()["choices"][0]["message"]["content"]

                st.success("AI Response")
                st.write(answer)

            except Exception:
                st.error(
                    "Unable to generate a response. "
                    "Please check your API settings and try again."
                )

st.divider()
st.caption("RecallDesk AI | Powered by Groq")
