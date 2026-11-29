import sys
import langchain
import langgraph
import streamlit
import pydantic
import requests
import langsmith

import langgraph.checkpoint.sqlite
from dotenv import load_dotenv

print("Python executable:", sys.executable)
print("Python version:", sys.version)
print("LangChain version:", langchain.__version__)

print("\nAll dependencies imported successfully!")
print("Environment verification: PASSED")