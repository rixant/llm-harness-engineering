import subprocess

def bash(command):
    output = subprocess.run(command, shell=True, capture_output=True, text=True)
    return output.stdout + output.stderr

def read_file(path):
    with open(path) as f:
        return f.read()

TOOLS_SCHEMA = [
    {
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
    },{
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
]


TOOLS = {
    "bash": bash,
    "read_file": read_file
}