# Topic 1 - Modules & packages
# A module is simply a Python file (.py) that contains reusable code.
# A package is a way to organize related Python modules into directories.

# Topic 2 - Exception Handling
try:
    result = 10 / 0
except ZeroDivisionError as error:
    print("Something went wrong:", error)

# try – Code that might fail.
# except – Handles the exception.
# else – Executes only if no exception occurred.
# finally – Executes whether an exception occurred or not.
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Result:", result)
finally:
    print("Execution completed")

# Manual exceptions
def generate_response(prompt):
    if not prompt:
        raise ValueError("Prompt invalid")
    return "AI Prompt"

try:
    response = generate_response("")
except ValueError as error:
    print("Error: ", error)


# Topic 3 - File Handling ( Python provides built-in open() function )
# file = open("notes.txt", "r")
# content = file.read()
# file.close()

# However, the preferred approach is using with ( it automatically closes the file, even if exception occurs )
# with open("notes.txt", "r") as file:
#     content = file.read()

# print(content)

# Topic 4 - JSON serialization & deserialization
import json

conversation = {
    "model": "gpt-model",
    "messages": [
        {"role": "user", "content": "Explain RAG"},
        {"role": "assistant", "content": "RAG combines retrieval and generation"}
    ]
}
# Serialization ( python obj -> JSON)
json_data = json.dumps(conversation, indent=4)
print(json_data)

# Deserialization ( JSON -> python obj )
parsed_data = json.loads(json_data)
print(parsed_data)

# json.dumps()	Python object → JSON string
# json.loads()	JSON string → Python object
# json.dump()	Python object → JSON file
# json.load()	JSON file → Python object


# Topic 5 - Environmental variables & .env ( pip install python-dotenv )
import os
api_key = os.getenv("OPENAI_API_KEY")







################################# TEST1 #################################
from llm_utils import generate_response, calculate_tokens

generate_response()
calculate_tokens()



################################# TEST2 #################################

def convert(str):
    try:
        response = int(str)
        print(response)
    except ValueError as error:
        print("Error:", error)

convert('3')


################################# TEST3 #################################
messages = [
    "Alice: Hey, are we still on for lunch today?\n",
    "Bob: Yes! Let's meet at noon at the usual spot.\n",
    "Alice: Sounds great, see you then!\n"
]

with open("conversations.txt", "w", encoding="utf-8") as file:
    file.writelines(messages)


with open("conversations.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)

################################# TEST4 #################################

import json

conversation = {
    "conversation_id": "conv_001",
    "model": "gemini",
    "messages": [
        {"role": "user", "content": "Hi! Can you help me learn Python file handling?"},
        {"role": "assistant", "content": "Of course! Start with open() and a with block."},
        {"role": "user", "content": "How do I read and write JSON files?"},
        {"role": "assistant", "content": "Use the json module with json.dump() and json.load()."},
        {"role": "user", "content": "Awesome, thanks for the clear explanation!"}
    ]
}

with open("conversation.json", "w", encoding="utf-8") as file:
    json.dump(conversation, file, indent=2)

with open("conversation.json", "r", encoding="utf-8") as file:
    loaded_conversation = json.load(file)

for msg in loaded_conversation["messages"]:
    if msg["role"] == "user":
        print(msg["content"])

################################# TEST5 #################################
import os
from dotenv import load_dotenv

load_dotenv()


print(os.getenv("MODEL_NAME"))
print(os.getenv("TEMPERATURE"))