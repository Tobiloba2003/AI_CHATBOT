# Q&A Chatbot
#from langchain.llms import OpenAI

from dotenv import load_dotenv

load_dotenv()  # take environment variables from .env 

import streamlit as st
import os
import pathlib
import textwrap

import google.generativeai as genai
import google.api_core.exceptions

from IPython.display import display
from IPython.display import Markdown

os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

## Function to load OpenAI model and get responses
model = genai.GenerativeModel(model_name="gemini-1.5-pro")

chat = model.start_chat(history=[])

def get_gemini_response(question):
    try:
        response = chat.send_message(question, stream=True)
        return response
    except google.api_core.exceptions.ResourceExhausted as e:
        return f"Quota exceeded: {e}\nSee: https://ai.google.dev/gemini-api/docs/rate-limits"
    except Exception as e:
        return f"An error occurred: {e}"

##initialize our streamlit app

st.set_page_config(page_title="Q&A Demo")

st.header("Gemini Application")

input = st.text_input("Input: ", key="input")

submit = st.button("Ask the question")

## If ask button is clicked

if submit:
    response = get_gemini_response(input)
    st.subheader("The Response is")
    if isinstance(response, str):
        st.error(response)
    else:
        for chunk in response:
            st.write(chunk.text)
            print("_"*80)
        st.write(chat.history)