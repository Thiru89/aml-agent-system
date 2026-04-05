import streamlit as st
import requests

st.title("AML Investigation System")

account_id = st.text_input("Account ID", "123")
name = st.text_input("Customer Name", "John Doe")

if st.button("Run Investigation"):
    response = requests.post(
        "http://localhost:8000/investigate",
        json={
            "account_id": account_id,
            "customer_name": name
        }
    )

    data = response.json()

    st.subheader("Result")
    st.json(data)

    if data["status"] == "REVIEW_REQUIRED":
        st.warning("⚠️ Human Review Required")
    else:
        st.success("✅ Auto Approved")