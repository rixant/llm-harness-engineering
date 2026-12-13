import os

from dotenv import load_dotenv
from openai import OpenAI
from tools import TOOLS_SCHEMA

load_dotenv()

llm = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

SYSTEM_PROMPT = """
    You are a coding agent. You jobs is code. Always code.
    Use the bash tool to inspect the files.
    Answer back to the user once files exploration is complete.

    Your current working directory is: {os.getcwd()}
"""


def call_llm(message, tools=None):
    response = llm.chat.completions.create(
        model="gemma4",
        messages=message,
        tools=tools or TOOLS_SCHEMA
    )


    output = response.choices[0].message

    print("\n Agent: ", output.content, "\n")


    completion_details = response.usage.completion_tokens_details
    prompt_details = response.usage.prompt_tokens_details

    usage = {
        "completion_tokens": response.usage.completion_tokens,
        "prompt_tokens": response.usage.prompt_tokens,
        "reasoning_tokens": getattr(completion_details, "reasoning_tokens", None),
        "cached_tokens": getattr(prompt_details, "cached_tokens", None),
    }


    return output, usage