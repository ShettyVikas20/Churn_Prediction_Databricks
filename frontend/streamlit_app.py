import requests
import streamlit as st

API_URL = (
    "http://localhost:8000"
)

st.title(
    "Dataset Upload Portal"
)

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file:

    st.write(
        f"Selected: {uploaded_file.name}"
    )

    if st.button(
        "Upload To Databricks"
    ):

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file,
                "text/csv"
            )
        }

        response = requests.post(
            f"{API_URL}/datasets/upload",
            files=files
        )

        if response.status_code == 200:

            result = response.json()

            st.success(
                "Dataset uploaded successfully"
            )

            st.json(result)

        else:

            st.error(
                response.text
            )