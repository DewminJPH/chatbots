import os
from dotenv import load_dotenv

import google.generativeai as genai

# Try to get the key from the environment (Streamlit Secrets)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# If it's not there, try loading the local .env file (for local development)
if not GOOGLE_API_KEY:
    load_dotenv()
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)
else:
    # This helps debug if the .env file isn't being read
    raise ValueError("GOOGLE_API_KEY not found. Check your .env file!")

# function to load gemini model for the chatbot
def load_gemini_model():
    gemini_model = genai.GenerativeModel("models/gemini-2.5-flash")
    return gemini_model

# function for image captioning using gemini model
def gemini_vision_response(prompt, image):
    gemini_vision_model = genai.GenerativeModel("models/gemini-2.5-flash")
    response = gemini_vision_model.generate_content([prompt, image])
    result = response.text
    return result

# function for embedding text using gemini model
def gemini_text_embedding_response(input_text):
    embedding_model = "models/gemini-embedding-001"
    embedding = genai.embed_content(model= embedding_model,
                                    content=input_text,
                                    task_type="retrieval_document")
    embedding_list = embedding["embedding"]
    return embedding_list

# function for question answering using gemini model
def gemini_qa_response(question, context):
    qa_model = genai.GenerativeModel("models/gemini-2.5-flash")
    response = qa_model.generate_content([question, context])
    result = response.text
    return result