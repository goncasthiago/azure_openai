import requests
from bs4 import BeautifulSoup

def extract_text_from_url(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            for script in soup(["script", "style"]):
                script.extract()
                script.decompose()
            text = soup.get_text(separator = ' ')
            linhas = text.split('\n')
            text_limpo = '\n'.join([linha for linha in linhas if linha.strip() != ''])
            return text_limpo
        else:
            print(f"Failed to retrieve the URL. Status code: {response.status_code}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

extract_text_from_url("https://dev.to/sravnay/ai-agent-building-block-web-automation-kc3")

## Expected output - A1:

import os
from openai import AzureOpenAI

from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
api_key = os.getenv('OPENAI_API_KEY')

#%pip install -qU langchain-openai

from langchain_openai import AzureChatOpenAI

model_name = "gpt-4o-mini"
deployment = "gpt-4o-mini"

client = AzureChatOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint = "https://full-azure-openai.openai.azure.com/",
    #azure_endpoint="https://full-azure-openai.openai.azure.com/",
    api_key = api_key,
    deployment_name = deployment,
    max_retries = 0

)

def translate_article(text, lang):
  messages = [
      {"role": "system","content":  "Voce atua como tradutor de textos"},
      { "role":  "user", "content": f"Traduza o {text} para o idioma {lang} e reponda em markdown "}
  ]

  response = client.invoke(messages)
  print(response.content)
  return response.content

translate_article("Build your own secure copilot and generative AI applications with Azure OpenAI Service", "portugues")

# Construa seu próprio copiloto seguro e aplicações de IA generativa com o Azure OpenAI Service

url = "https://dev.to/sravnay/ai-agent-building-block-web-automation-kc3"
text = extract_text_from_url(url)
article = translate_article(text, "pt-br")
print(article)


## Expected output - A2