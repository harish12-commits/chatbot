import os
from dotenv import load_dotenv
import streamlit as st
from langchain_perplexity import ChatPerplexity
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables from .env
load_dotenv()

def build_chatbot():
    # Make sure OPENAI_API_KEY is set for internal OpenAI client
    os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

    # Initialize Perplexity model
    llm = ChatPerplexity(
        model="sonar",
        temperature=0.7,
        pplx_api_key=os.getenv("PPLX_API_KEY"),
    )

    # Create reusable prompt
    system_template = "You are a helpful assistant."
    human_template = "{user_input}"

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_template),
        ("user", human_template),
    ])

    return llm, prompt


def main():
    st.set_page_config(page_title="🤖 Perplexity Chatbot", layout="centered")
    st.title("💬 Perplexity-Powered Chatbot")

    # Initialize chatbot
    llm, prompt = build_chatbot()

    # Chat history in session state
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Input box
    if user_input := st.chat_input("Type your message..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        # Format prompt for LLM
        formatted = prompt.format(user_input=user_input)

        # Get bot response
        resp = llm.invoke(formatted)
        bot_reply = resp.content

        st.session_state.messages.append({"role": "assistant", "content": bot_reply})
        with st.chat_message("assistant"):
            st.markdown(bot_reply)


if __name__ == "__main__":
    main()