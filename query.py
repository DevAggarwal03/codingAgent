from logger import logTokenUsage 
from google.genai.types import GenerateContentConfig 
from google.genai import Client
from google.genai.types import Content 
from typing import List
from prompts import system_prompt
from functions.schemas_for_llm.list_available_functions import available_functions

def queryGemini(client: Client, messages: List[Content], isVerbose: bool, user_prompt: str):
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config = GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions]
        ) 
    )
    if isVerbose:
        print('User prompt: ', user_prompt)
        logTokenUsage(response=response)

    if not response.function_calls == None:
        for fnCall in response.function_calls: 
            print(f'Calling function: {fnCall.name}({fnCall.args})')
    print(response.text)