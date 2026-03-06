from dotenv import load_dotenv
import os
load_dotenv()
if __name__ == "__main__":
    print('Hello, langgraph agent!')
    print(os.getenv('GOOGLE_GENAI_API_KEY'))

