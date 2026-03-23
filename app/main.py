from app.llm.llm_client import get_response

if __name__ == "__main__":
    res = get_response("Explain AI in 1 line")
    print(res)