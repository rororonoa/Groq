from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Initialize the model
llm = ChatGroq(
    model_name="meta-llama/llama-4-maverick-17b-128e-instruct",
    temperature=0.7  # Adjust creativity
)

# Create a prompt template
prompt = ChatPromptTemplate.from_template("Question: {question}\nAnswer:")

while True:
    user_input = input("\nHow may I help you (or type 'exit' to quit): ")

    if user_input.lower() == "exit":
        print("\nThankyou, Goodbye!")
        break

    # Format the prompt with user input
    chain = prompt | llm
    response = chain.invoke({"question": user_input})

    print("\nAI Answer:", response.content)