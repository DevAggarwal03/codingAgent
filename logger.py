def logTokenUsage(response):
    if response.usage_metadata == None:
        raise RuntimeError("Error while using gemini")
    print(f'prompt tokens: {response.usage_metadata.prompt_token_count} \nresponse tokens: {response.usage_metadata.candidates_token_count}')
