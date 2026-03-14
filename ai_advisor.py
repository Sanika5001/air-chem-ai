from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_ai(question, air_data):

    prompt = f"""
You are an environmental scientist.

Current Air Data:
{air_data}

Answer the user's question in simple health advice.

User Question:
{question}
"""

    response = client.chat.completions.create(

        model="gpt-4o-mini",

        messages=[
            {"role": "system", "content": "You are a helpful environmental scientist."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content