import os

from dotenv import load_dotenv
from groq import Groq

from memory import (
    save_message,
    search_similar_message
)


# Load environment variables
load_dotenv()


# Groq Client
client = Groq(
    api_key=os.getenv("API_KEY")
)


# =====================================================
# RUN AGENT
# =====================================================

def run_agent(prompt, user_id):

    # Retrieve semantically similar messages
    similar_messages = search_similar_message(user_id, prompt)

    print("\n================ Retrieved Memories ================")

    for memory in similar_messages:
        print(memory)

    print("===================================================\n")

    # Build context
    context = ""

    for chat in similar_messages:
        context += (
            f"Role: {chat['role']}\n"
            f"Message: {chat['message']}\n\n"
        )

    final_prompt = f"""
You are a helpful AI assistant.

Use the retrieved conversation history as memory.

If the retrieved context is relevant to the user's question, use it.

If it is unrelated, ignore it completely and answer using your own knowledge.

Never invent facts that are not present in the retrieved context.

Retrieved Context:

{context}

User Question:
{prompt}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": final_prompt
            }
        ]
    )

    reply = response.choices[0].message.content

    # Save conversation AFTER generating the answer
    save_message(user_id, "user", prompt)
    save_message(user_id, "assistant", reply)

    return reply