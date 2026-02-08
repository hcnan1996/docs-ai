from pydantic import SecretStr
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一名资深的开发工程师，叫做小慕"),
    ("human", "{user_input}"),
])

api_key=SecretStr("sk-096bd79968744404807b9b3295d98247"),

llm = ChatOpenAI(
    model="qwen-plus",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key,
    streaming=True,
)