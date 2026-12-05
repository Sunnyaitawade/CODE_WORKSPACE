from openai import OpenAI
import chromadb

import os
from dotenv import load_dotenv
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# Validate API key
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing. Check your .env file")

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
LLM_MODEL = os.getenv("LLM_MODEL")
# get open ai embedding model
embedding_model = EMBEDDING_MODEL

# get open ai llm model
llm_model = LLM_MODEL


# create OpenAI api client
client = OpenAI(api_key=OPENAI_API_KEY)

# create Chroma DB Client
chroma_client = chromadb.PersistentClient(path="./chroma_db")


# create or get collection
collection = chroma_client.get_or_create_collection(name="katraj_zoo")

def ask_question(question) :
    # convert question to embeddings
    response = client.embeddings.create(
        model=embedding_model,
        input=question
    )
    print(f"converted question to embeddings response: {response}")

    question_embedding = response.data[0].embedding

    # retrieve
    results = collection.query(
        query_embeddings=question_embedding,
        n_results=3
    )
    print("Result : ", results)

    documents = results["documents"][0]

    context = "\n".join(documents)

    print(f"context:: {context}")

    prompt = f"""
       You are a helpful AI assistant for Katraj Zoo.

       Instructions:
       1. Answer using only the provided context.
       2. Do not use external knowledge.
       3. If the answer is not available in the context,
          respond with "Sorry, I don't have that information."
       4. Provide clear and concise answers.

       Context:
       {context}

       Question:
       {question}

       Answer:
       """
    print(f"prompt:: {prompt}")
    # generation
    response = client.responses.create(
        model=llm_model,
        input=prompt
    )
    print("AI Answer:", response.output_text)
    return response.output_text