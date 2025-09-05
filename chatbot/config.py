"""
Configuration file for the LangChain chatbot application.

To use this application, you need to set the following environment variables:

1. Create a .env file in the chatbot directory with:
   OPENAI_API_KEY=your_actual_openai_api_key_here
   
2. Optional environment variables:
   LANGCHAIN_API_KEY=your_langchain_api_key_here
   LANGCHAIN_TRACING_V2=true

You can get your OpenAI API key from: https://platform.openai.com/api-keys
You can get your LangChain API key from: https://cloud.langchain.com/
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Required configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY")
LANGCHAIN_TRACING_V2 = os.getenv("LANGCHAIN_TRACING_V2", "true")

# Validation
def validate_config():
    """Validate that required configuration is present."""
    if not OPENAI_API_KEY:
        raise ValueError(
            "OPENAI_API_KEY environment variable is not set. "
            "Please create a .env file with your OpenAI API key."
        )
    return True
