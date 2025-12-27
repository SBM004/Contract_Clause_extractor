...existing code...import tiktoken

def estimate_token(text: str) -> int:
    encoder=tiktoken.encoding_for_model('gpt-3.5-turbo')

    token=encoder.encode(text)
    return len(token)
