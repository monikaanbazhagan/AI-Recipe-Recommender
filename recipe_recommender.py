from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Gemini Model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=api_key
)

# Prompt Template
prompt = PromptTemplate(
    input_variables=["ingredients"],
    template="""
    Suggest 2 recipes using these ingredients:
    {ingredients}
    """
)

# LCEL Chain
chain = prompt | llm

# Memory
store = {}

def get_session_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# History Chain
chain_with_history = RunnableWithMessageHistory(
    chain,
    get_session_history
)

# Chat Loop
while True:
    user_input = input("Enter ingredients: ")

    if user_input.lower() == "exit":
        break

    try:
        response = chain_with_history.invoke(
            {"ingredients": user_input},
            config={"configurable": {"session_id": "user1"}}
        )

        print("\nRecipe Suggestions:")
        print(response.content)

    except Exception as e:
        print("Error:", e)