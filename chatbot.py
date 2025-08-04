
import os
from openai import OpenAI


client = OpenAI(api_key="sk-your-real-api-key-here")

def chat_with_ai():
    print("AI Chatbot (type 'exit' to quit)")
    messages = [
        {"role": "system", "content": "You are a friendly assistant."}
    ]

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Chatbot: Bye!")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages
            )
            reply = response.choices[0].message.content
            print("Chatbot:", reply)
            messages.append({"role": "assistant", "content": reply})

        except Exception as e:
            print("Error:", e)

chat_with_ai()
