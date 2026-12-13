from email import message
from llm import SYSTEM_PROMPT, call_llm
from tools import TOOLS
from ui import ui

ui.banner()

messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

while True:

    user_input = ui.ask()

    if not user_input:
        break

    messages.append(
        {"role": "user", "content": user_input}
    )


    while True:

        with ui.working():
            message, usage = call_llm(messages)

        messages.append(message.model_dump(exclude_none=True))
        ui.usage(usage)

        if message.content:
            ui.agent(message.content)

        if not message.tool_calls:
            break

        import json

        for tool_call in message.tool_calls:
            function_name = tool_call.function.name
            function_arguments = json.loads(tool_call.function.arguments)
            result = TOOLS[function_name](**function_arguments)
            ui.tool(function_name, function_arguments, result)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            })
            

ui.summary()

