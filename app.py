from google import genai # import the google generative AI library
import os   # because we need to access environment variables
from dotenv import load_dotenv # to load environment variables from a .env file
import time # to add a delay before the next question

load_dotenv() # Load environment variables from .env file

client = genai.Client(api_key=os.environ['GEMINIAI_API_KEY']) 


while True:
  question = input("User: ")

  if question.lower() not in ['bye','Bye', 'exit', 'Exit'] :
    response = client.models.generate_content(
      model="gemini-2.0-flash",
      contents = question,
      config={
        "max_output_tokens":50,
        "temperature":0,
      }      
    )
    print(f"AI: {response.text}")
    time.sleep(1) # add a delay of 1 second before the next question
  else:
    print("AI: Goodbye!")
    break