from ollama import chat

from agent.tools.fund_tools import search_fund


while True:

    question = input("\nYou : ")

    if question.lower() == "exit":
        break

    funds = search_fund(question)

    prompt = f"""
User Question:

{question}

Search Results:

{funds}

Answer naturally.
"""

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    print("\nAssistant:\n")

    print(response.message.content)