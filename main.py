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

def main():

    argParser = argparse.ArgumentParser(description='parses the arguments passed')
    argParser.add_argument("user_prompt", type=str, help="Pass a prompt to the coding agent")
    argParser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = argParser.parse_args()

    client = genai.Client(api_key=api_key)

    if args.user_prompt is None:
        print('Requires a prompt')
        sys.exit(1)
    
    prompt = args.user_prompt
    isVerbose = args.verbose
    isLoopComp = False
    
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    for _  in range (20):

        queryGemini(client, messages, isVerbose, prompt, isLoopComp)
        if isLoopComp:
            break
    
    if not isLoopComp:
        print(f'PROGRAM: something went wrong all iterations completed but no end')
        sys.exit(1)

main()