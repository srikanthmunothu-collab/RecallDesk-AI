
import streamlit as st

st.set_page_config(
    page_title="RecallDesk AI",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ RecallDesk AI")
st.subheader("AI-Powered E-commerce Customer Support")

st.info("Prototype mode: Persistent Hindsight memory and AI integration will be added next.")

# Customer details
customer_id = st.text_input("Customer ID")

# Customer complaint
complaint = st.text_area(
    "Describe your problem",
    placeholder="Example: My order has not arrived yet."
)

# Initialize conversation history
if "history" not in st.session_state:
    st.session_state.history = []

if st.button("Submit Complaint"):
    if customer_id.strip() and complaint.strip():

        st.session_state.history.append({
            "customer": customer_id,
            "complaint": complaint
        })

        st.success("Your complaint has been recorded!")

        st.write("**Customer ID:**", customer_id)
        st.write("**Your complaint:**", complaint)

        st.write(
            "Thank you for contacting us. "
            "Our support team will help you with your issue."
        )

    else:
        st.warning("Please enter your Customer ID and complaint.")

# Display conversation history
st.divider()
st.subheader("📋 Recent Complaints")

for item in reversed(st.session_state.history):
    st.write("Customer:", item["customer"])
    st.write("Complaint:", item["complaint"])
    st.divider()

st.caption("RecallDesk AI | Project Prototype")
