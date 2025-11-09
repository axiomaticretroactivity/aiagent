import os
import sys
from dotenv import load_dotenv
from functions.get_files_info import schema_get_files_info
from functions.get_files_info import get_files_info
from functions.get_file_content import schema_get_file_content
from functions.get_file_content import get_file_content
from functions.run_python_file import schema_run_python_file
from functions.run_python_file import run_python_file
from functions.write_file import schema_write_file
from functions.write_file import write_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai

client = genai.Client(api_key=api_key)

from google.genai import types

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

functions_dict = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file,
}

hardcoded_working_directory = "./calculator"

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    if function_call_part.name in functions_dict:
        kwargs = dict(function_call_part.args)

        if function_call_part.name == "get_file_content":
            if "directory" in kwargs and "file_path" not in kwargs:
                kwargs["file_path"] = kwargs.pop("directory")
        elif function_call_part.name == "run_python_file":
            # coerce args to list if needed
            if "args" in kwargs and isinstance(kwargs["args"], str):
                kwargs["args"] = [kwargs["args"]]
        elif function_call_part.name == "write_file":
    # model might send 'directory' instead of 'file_path'
            if "directory" in kwargs and "file_path" not in kwargs:
                kwargs["file_path"] = kwargs.pop("directory")

        function_result = functions_dict[function_call_part.name](hardcoded_working_directory, **kwargs)
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": function_result},
            )
        ],
    )


if len(sys.argv) < 2:
        print("Usage: python3 main.py <prompt>")
        sys.exit(1)
user_prompt = str(sys.argv[1])
messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info, 
        schema_get_file_content, 
        schema_run_python_file,
        schema_write_file
    ]
)

def main():
    for loop in range(20):
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash-001", 
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt),
            )
            for candidate in response.candidates:
                messages.append(candidate.content)
            

            if response.function_calls:
                for call in response.function_calls:
                    print(f"Calling function: {call.name}({call.args})")
                    function_call_result = call_function(call)
                    if function_call_result.parts[0].function_response.response:
                        for arg in sys.argv:
                            if arg in ("-v", "--verbose"):
                                print(f"-> {function_call_result.parts[0].function_response.response}")
                        
                        messages.append(types.Content(role="user", parts=function_call_result.parts))
                    else:
                        raise Exception("Fatal Error: no result from called function!")
        except Exception as e:
            print(f"Error in generating content process: {e}")

        print(f"Loop {loop}")
        print(f"Length of messages: {len(messages)}")
        print(f"Response contains function_calls: {bool(response.function_calls)}")
        print(f"Response contains text: {bool(response.text)}")

        if response.text and not response.function_calls:
            print(response.text)
            for arg in sys.argv:
                if arg in ("-v", "--verbose"):
                    print(f"User prompt: {user_prompt}")
                    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
                    break
            break


if __name__ == "__main__":
    main()
