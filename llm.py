from langchain_groq import ChatGroq

groq = ChatGroq(
    model_name="openai/gpt-oss-20b",
    streaming = True
)

llm = groq
