from langchain_groq import ChatGroq

llm = ChatGroq(
    model_name="qwen/qwen3.6-27b",
    temperature=0.7,
)