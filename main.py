import os
from langchain_perplexity import ChatPerplexity
from langchain_core.prompts import ChatPromptTemplate

def build_chatbot():
    # Load Perplexity model
    llm = ChatPerplexity(
        model="llama-3.1-sonar-large-128k-chat",   # correct model name
        temperature=0.7,
        pplx_api_key=os.getenv("PPLX_API_KEY"),
    )
    # the rest of your function...


    # Create a reusable prompt
    system_template = "You are a helpful assistant."
    human_template = "{user_input}"

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_template),
        ("user", human_template),
    ])

    return llm, prompt

def chat_run(llm, prompt):
    print("🤖 Chatbot ready! Type ‘exit’ to quit.")
    while True:
        user = input("You: ")
        if user.lower().strip() in ("exit", "quit", "bye"):
           print("Bot: Goodbye!")
           break

    # safer: use .format to return plain text
        formatted = prompt.format(user_input=user)

        resp = llm.invoke(formatted)
        print("Bot:", resp.content)

if __name__ == "__main__":
    llm, prompt = build_chatbot()
    chat_run(llm, prompt)