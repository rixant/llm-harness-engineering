from email import message
from llm import SYSTEM_PROMPT, read_file, bash, call_llm, user_input

user_input = input("Enter your prompt:")

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": user_input}
]


while True:
    message, usage = call_llm(messages)
    messages.append(message.model_dump(exclude_none=True))

    if message.content:
        print("\nAgent: ", message.content, "\n")

    if not message.tool_calls:
        break

    import json
    tool_call = message.tool_calls[0]
    function_name = tool_call.function.name
    function_arguments = json.loads(tool_call.function.arguments)
    if function_name == "bash":
        result =bash(**function_arguments)
    elif function_name == "read_file":
        result =read_file(**function_arguments)

    print("Result: ", result)

