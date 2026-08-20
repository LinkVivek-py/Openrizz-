from langchain_groq import ChatGroq

groq = ChatGroq(
    model_name="qwen/qwen3.6-27b",
    streaming=True,
)

llm = groq
