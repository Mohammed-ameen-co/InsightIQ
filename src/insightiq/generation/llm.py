from langchain_google_genai import ChatGoogleGenerativeAI

from insightiq.config.settings import GEMINI_API_KEY,GEMINI_MODEL_NAME

def create_llm()-> ChatGoogleGenerativeAI:
    # Step 1: validate api key

    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. Please check your .env file."
        )

    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL_NAME,
        google_api_key=GEMINI_API_KEY
    )

    return llm