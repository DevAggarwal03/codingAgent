import os
import sys 
from dotenv import load_dotenv
from google import genai
from query import queryGemini
from google.genai import types
import argparse

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None: 
    raise RuntimeError("ERROR: No api key found!")

def checkPath(directory: str):
    abs_path = os.path.abspath(directory)
    if not os.path.isdir(abs_path):
        return [False, None]
    
    return [True, abs_path]

def main():
    workingDir = ""
    isVerbose = False
    try:
        while True:
            workingDir = input('Specify the working Directory where you would like the agent to work on: ') 
            print('\n')

            [isValidPath, abs_working_dir] = checkPath(workingDir)
            if not isValidPath:
                print(f'\nGiven path to the working directory: {abs_working_dir} is not a valid directory, Please try again')
                continue

            inputVerbose = input('Use the verbose option? (YES/NO)', )
            if len(inputVerbose.strip()) > 0 and not inputVerbose.lower() == 'no' : 
                isVerbose = True

            break
    except KeyboardInterrupt:
        print('\nHope to see you next time!!!')
    
    print('\nstarting agent...\n')

    try:
        while True: 
            userInput = ""

            while len(userInput) == 0: 
                userInput = input('AGENT: What would you like to do?\n')

                if len(userInput) == 0:
                    print('Requires a prompt')

            client = genai.Client(api_key=api_key)
            prompt = userInput 
            isLoopComp = False
            messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

            for _ in range (20):

                isLoopComp = queryGemini(client, messages, isVerbose, prompt, workingDir)
                if not isLoopComp == None or isLoopComp == True:
                    break
            
            if isLoopComp == None:
                print(f'PROGRAM: something went wrong all iterations completed but no end')
            
    except KeyboardInterrupt:
        print('\nThank you for using the service!!!')

main()