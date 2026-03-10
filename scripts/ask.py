import warnings
from langchain_core._api.deprecation import LangChainDeprecationWarning
warnings.filterwarnings("ignore", category=LangChainDeprecationWarning)
warnings.filterwarnings("ignore")
import os
os.environ["TOKENIZERS_PARALLELISM"] = "false"

from app.assistant import ask_question

question = input("Ask DevAtlas: ")

answer, sources = ask_question(question)

print("\nAnswer:\n")
print(answer)

print("\nSources:")

for s in sources:
    print("-", s)