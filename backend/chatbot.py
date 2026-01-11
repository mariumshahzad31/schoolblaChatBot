from .llmen import ask_llm

def get_response(user_input: str) -> str:
    return ask_llm(user_input)
