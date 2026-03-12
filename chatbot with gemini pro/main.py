import os
import streamlit as st
import time
from PIL import Image
from streamlit_option_menu import option_menu
from gemini_utility import load_gemini_model
from gemini_utility import gemini_vision_response
from gemini_utility import gemini_text_embedding_response
from gemini_utility import gemini_qa_response

working_dir = os.path.dirname(os.path.abspath(__file__))

# setting up the page configuration
st.set_page_config(
    page_title="Chatbot with Gemini",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="expanded"
)

with st.sidebar:
    selected = option_menu(
        menu_title="Gemini AI",
        options=["Home", "Chatbot", "Image Captioning", "Embed text", "Ask me anything"],
        icons=["house", "chat-dots", "image-fill","textarea-t","patch-question-fill"],
        menu_icon="robot",
        default_index=0
    )

# function to translate the role between streamlit and gemini pro
def translate_role_for_streamlit(user_role):
    if user_role == "model":
        return "assistant"
    else:
        return user_role


def stream_data(text):
    for word in text.split():
        yield word + " "
        time.sleep(0.2)

if selected == "Home":
    st.title("Welcome to the Gemini AI Chatbot!✨")
    home_text = """This is a simple chatbot application built using Streamlit and Google's Gemini Flash model. You can ask questions, get image captions, embed text, and more. Use the sidebar to navigate through different features of the chatbot."""

    st.write_stream(stream_data(home_text))
    




if selected == "Chatbot":
    model = load_gemini_model()

    # initialize the chat session in streamlit if not already present
    if "chat_session" not in st.session_state:
        st.session_state.chat_session = model.start_chat(history=[])
    
    # streamlit page title
    st.title("🤖Chatbot")

    # display the chat history
    for message in st.session_state.chat_session.history:
        with st.chat_message(translate_role_for_streamlit(message.role)):
            st.markdown(message.parts[0].text)

    # input field for user message
    user_prompt = st.chat_input("Ask from Gemini...")

    if user_prompt:
        st.chat_message("user").markdown(user_prompt)

        gemini_response = st.session_state.chat_session.send_message(user_prompt)

        # display the response from Gemini Pro
        with st.chat_message("assistant"):
            st.markdown(gemini_response.text)

if selected == "Image Captioning":
    st.title("📷 Image Captioning with Gemini Vision")

    uploaded_image = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

    if st.button("Generate Caption"):
        image = Image.open(uploaded_image)

        col1, col2 = st.columns(2)

        with col1:
            resized_image = image.resize((800, 500))
            st.image(resized_image)

        default_prompt = "Write a short description of the image."

        # getting the response from gemini vision model
        caption = gemini_vision_response(default_prompt, image)

        with col2:
            st.info(caption)

if selected == "Embed text":
  st.title("🔤 Text Embedding with Gemini")

  input_text = st.text_area("Enter the text you want to embed:")

  if st.button("Generate Embedding"):
    embedding = gemini_text_embedding_response(input_text)
    st.markdown(embedding)

if selected == "Ask me anything":
    st.title("❓ Ask me anything with Gemini")

    question = st.text_input("Enter your question:")
    context = st.text_area("Enter the context for better answer:")

    if st.button("Get Answer"):
        answer = gemini_qa_response(question, context)
        st.info(answer)