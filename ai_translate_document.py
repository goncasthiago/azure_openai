#!pip install requests python-docx
from inspect import Parameter
import requests
from docx import Document
import uuid

from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
api_key = os.getenv('OPENAI_API_KEY')

# Azure Translator configuration
endpoint = "https://api.cognitive.microsofttranslator.com"
location = "westus2"
language_destination = "pt-br"

# Function to translate text using Azure Translator API
def translator_document(text, target_language):
  path = '/translate'
  constructed_url = endpoint + path
  headers = {
      'Ocp-Apim-Subscription-Key': azureKey,
      'Ocp-Apim-Subscription-Region': location,
      'Content-type': 'application/json',
      'X-ClientTraceId': str(uuid.uuid4())
  }
  body = [{
      'text': text
  }]
  params = {
      'api-version': '3.0',
      'from': 'en',
      'to': target_language
  }
  request = requests.post(constructed_url,params=params, headers=headers, json=body)
  response = request.json()
  try:
    return response[0]["translations"][0]["text"]
  except (KeyError, IndexError) as e:
    print(f"Error processing API response: {e}")
    print(f"API response: {response}")
    return None

# Test
# translator_document("In recent years, the rapid advancement of artificial intelligence (AI) has transformed various sectors", language_destination)

# Function to translate a .docx document
def translate_document(path):
    document = Document(path)
    full_text= []
    for paragraph in document.paragraphs:
        full_text_translated = translator_document(paragraph.text, language_destination)
        full_text.append(full_text_translated)


    translated_doc = Document()
    for line in full_text:
        translated_doc.add_paragraph(line)

    path_translated = path.replace('.docx', f'_{language_destination}_translated.docx')
    translated_doc.save(path_translated)
    return path_translated

# Example usage
input_file = "/content/AI-agents-en.docx"
translate_document(input_file)