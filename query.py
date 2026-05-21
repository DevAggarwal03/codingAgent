from logger import logTokenUsage 
from google.genai.types import GenerateContentConfig 
from google.genai import Client
from google.genai.types import Content 
from typing import List
from prompts import system_prompt
from functions.schemas_for_llm.list_available_functions import available_functions
from callFunctions import callFunction
from google.genai import types

def queryGemini(client: Client, messages: List[Content], isVerbose: bool, user_prompt: str, workingDir: str):
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config = GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions]
        ) 
    )
    for candidate in response.candidates:
        messages.append(candidate.content)

    if isVerbose:
        print('USER: ', user_prompt)
        logTokenUsage(response=response)

    if not response.function_calls == None:
        for fnCall in response.function_calls: 
            print(f'\nTOOL: Calling function: {fnCall.name}')
            func_call_response = callFunction(fnCall, workingDir=workingDir)
            messages.append(func_call_response)
    else:
        print(f'\nMODEL: {response.text}')
        messages.append(types.Content(role='model', parts=[types.Part(text=response.text)]))
        return True