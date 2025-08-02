
import streamlit as st
import requests

st.set_page_config(page_title="StudyMate", layout="centered")
st.title("📘 STUDYMATE - HAVE FUN ")

# Upload PDF file
uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

# Question input
question = st.text_input("Enter your question about the PDF")

# Submit button
if st.button("Get Answer"):
    if uploaded_file and question:
        files = {"pdf": uploaded_file}
        data = {"question": question}

        try:
            response = requests.post("http://127.0.0.1:8000/ask", files=files, data=data)
            st.write("Status Code:", response.status_code)
            st.write("Response Text:", response.text)

            if response.status_code == 200:
                answer = response.json().get("answer", "No answer returned.")
                st.success("Answer:")
                st.write(answer)
            else:
                st.error(f"Error: {response.status_code} - {response.text}")

        except requests.exceptions.RequestException as e:
            st.error(f"Request failed: {e}")

    else:
        st.warning("Please upload a PDF and enter a question.")
        