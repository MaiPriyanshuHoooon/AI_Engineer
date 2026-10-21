import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key not found")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-20b"

def llm_call(prompt):
    message={
        "role":"user",
        "content": prompt
    }

    messages = [message]
    response = client.chat.completions.create(model = model, messages = messages)
    ans = response.choices[0].message.content
    return ans

bad_prompt = """
#ROLE:
You are a support assistant at a mobile/laptop company
#TASK:
You have to classify the issue in a category manner
#CONSTRAINTS:
You have to classify the issue in one of these three categories: billing, technical, return
#OUTPUT:
Your answer should be only in one word only and it should only be one of the categories given in constraints.
#Example:
For instance, if a user complain says he wants a refund then category is return
#Fallback:
If any of the query of the user is unrelated to the categories mentioned then the answer should be other
This is a user complaint:
My marriage is broke.
"""

print(llm_call(bad_prompt))