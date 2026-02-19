from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
import httpx
import os

BASE_URL = "https://genailab.tcs.in"
AZURE_API_KEY = "xxxxxxxxxxxxxxxx"  # ⚠️ regenerate this key immediately

client = httpx.Client(verify=False)

def get_llm():
    return AzureChatOpenAI(
        azure_endpoint=BASE_URL,
        azure_deployment="azure/genailab-maas-gpt-4o-mini",
        api_version="2024-02-01",
        api_key=AZURE_API_KEY,
        temperature=0.7,
        http_client=client
    )

def get_embeddings():
    return AzureOpenAIEmbeddings(
        azure_endpoint=BASE_URL,
        azure_deployment="azure/genailab-maas-text-embedding-3-large",
        api_version="2024-02-01",
        api_key=AZURE_API_KEY,
        http_client=client
    )