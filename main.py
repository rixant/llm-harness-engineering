import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

llm = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
    )


user_input = input("Enter a prompt: ")

SYSTEM_PROMPT = """
    You are a coding agent. You jobs is code. Always code.
"""

response = llm.chat.completions.create(
    model="gemma3",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]
)

output = response.choices[0].message.content

completion_details = response.usage.completion_tokens_details
prompt_details = response.usage.prompt_tokens_details

usage = {
    "completion_tokens": response.usage.completion_tokens,
    "prompt_tokens": response.usage.prompt_tokens,
    "reasoning_tokens": getattr(completion_details, "reasoning_tokens", None),
    "cached_tokens": getattr(prompt_details, "cached_tokens", None),
}

print("\n Agent: ", output, "\n")
print("\n Usage: ", usage, "\n")