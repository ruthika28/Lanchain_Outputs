from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import json

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id='Qwen/Qwen2.5-72B-Instruct',
    task='text-generation'
)

model = ChatHuggingFace(llm=llm)

prompt = """Write a review of the movie Inception.
Respond ONLY in this JSON format, nothing else:
{
    "summary": "...",
    "sentiment": "..."
}"""

result = model.invoke(prompt)
parsed = json.loads(result.content)
print(parsed)