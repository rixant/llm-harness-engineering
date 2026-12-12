import os

from dotenv import load_dotenv
from openai import OpenAI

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

BASH_TOOL = {
    "type": "function",
    "function": {
        "name": "bash",
        "description": "Run a shell command and return the output.",
        "parameters": {
            "type": "object",
            "properties": {
                "command": {"type": "string", "description": "The command to execute."}
            },
            "required": ["command"]
            },
    },
}

READ_FILE_TOOL = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Read a file and return the content.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "The path to the file."}
            },
            "required": ["path"]
        },
    },
}


def bash(command):
    output = subprocess.run(command, shell=True, capture_output=True, text=True)
    return output.stdout + output.stderr

def read_file(path):
    with open(path) as f:
        return f.read()

def call_llm(message):
    response = llm.chat.completions.create(
        model="gemma4",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ],
        tools=[BASH_TOOL, READ_FILE_TOOL]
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