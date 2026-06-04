# Azure Translator — Tradução de Documentos e URLs

Scripts Python para tradução automática de documentos Word e conteúdo de URLs de inglês para português brasileiro, utilizando a API do Azure Translator (Cognitive Services).

## Scripts

| Arquivo | Descrição |
|---------|-----------|
| `ai_translate_document.py` | Traduz arquivos `.docx` parágrafo por parágrafo |
| `ai_translate_url.py` | Traduz o conteúdo textual de uma URL |

## Tecnologias

- **Python 3**
- **Azure Translator API** — Cognitive Services
- **python-docx** — leitura e escrita de arquivos Word

## Configuração

```env
AZURE_TRANSLATOR_KEY=sua_chave
AZURE_TRANSLATOR_REGION=sua_regiao
```

```bash
pip install -r requirements.txt
python ai_translate_document.py
```

O documento traduzido é salvo com sufixo `_pt-br_translated.docx`.