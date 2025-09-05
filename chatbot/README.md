# LangChain Chatbot with OpenAI

A simple chatbot application built with LangChain and OpenAI, featuring a Streamlit web interface.

## Setup Instructions

### 1. Install Dependencies
Make sure you have the required packages installed:
```bash
pip install -r ../requirements.txt
```

### 2. Set Up Environment Variables
Create a `.env` file in the `chatbot` directory with your API keys:

```env
# Required: Your OpenAI API key
OPENAI_API_KEY=your_actual_openai_api_key_here

# Optional: LangChain API key for tracing
LANGCHAIN_API_KEY=your_langchain_api_key_here

# Optional: Enable LangChain tracing
LANGCHAIN_TRACING_V2=true
```

**Important:** Replace `your_actual_openai_api_key_here` with your real OpenAI API key.

### 3. Get Your API Keys
- **OpenAI API Key**: Visit [OpenAI Platform](https://platform.openai.com/api-keys) to get your API key
- **LangChain API Key** (optional): Visit [LangChain Cloud](https://cloud.langchain.com/) to get your API key

### 4. Run the Application
```bash
cd chatbot
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`.

## Features
- Interactive chat interface using Streamlit
- Powered by OpenAI's GPT models
- Built with LangChain for easy prompt management
- Optional LangChain tracing for debugging

## Troubleshooting
- If you get an error about missing API keys, make sure your `.env` file is properly configured
- Ensure the `.env` file is in the same directory as `app.py`
- Check that your OpenAI API key is valid and has sufficient credits
