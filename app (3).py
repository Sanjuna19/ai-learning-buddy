
import streamlit as st
from google import genai

import os
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="AI Learning Buddy")

st.title("🎓 AI Learning Buddy")

topic = st.text_input("Enter a Topic")

option = st.selectbox(
    "Choose Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Ask Anything"
    ]
)

if st.button("Generate"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")

    else:

        if option == "Explain Concept":
            prompt = f"Explain {topic} in simple language."

        elif option == "Real-Life Example":
            prompt = f"Give one real-life example of {topic}."

        elif option == "Generate Quiz":
            prompt = f"Create 5 multiple-choice questions with answers on {topic}."

        else:
            prompt = topic

        try:
            response = client.models.generate_content(
                model="gemini-flash-latest",
                contents=prompt
            )

            st.success("Response Generated")
            st.write(response.text)

        except Exception as e:
            st.error(e)
