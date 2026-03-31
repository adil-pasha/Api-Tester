import streamlit as st
from api_client import APIClient
import json

st.set_page_config(page_title="API Testing Tool", layout="centered")

st.title("🔗 API Testing Framework (Streamlit)")
st.write("Test APIs easily with different HTTP methods")

client = APIClient()

endpoint = st.text_input("Enter Endpoint", "/users")
method = st.selectbox("Select Method", ["GET", "POST", "PUT", "DELETE"])

data = None
if method in ["POST", "PUT"]:
    raw_data = st.text_area("Enter JSON Body", '{"name": "Batman"}')
    try:
        data = json.loads(raw_data)
    except:
        st.error("Invalid JSON format")

if st.button("Send Request"):
    response = client.request(method, endpoint, data)

    st.subheader("📊 Response")
    st.write("Status Code:", response.status_code)
    st.write("Response Time:", response.elapsed.total_seconds(), "seconds")

    try:
        st.json(response.json())
    except:
        st.write(response.text)

    st.subheader("📌 Headers")
    st.write(dict(response.headers))