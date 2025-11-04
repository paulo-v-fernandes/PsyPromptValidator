# Sistema de Teste de Artefatos de Prompt

Sistema simples para testar prompts em diferentes LLMs.

## 🔑 Obtendo Chaves de API

### OpenAI
1. Acesse: https://platform.openai.com/api-keys
2. Clique em "Create new secret key"
3. Copie a chave (começa com `sk-`)

**Modelos disponíveis:** `gpt-3.5-turbo`, `gpt-4-turbo`, `gpt-4o`

### Google Gemini
1. Acesse: https://aistudio.google.com/app/apikey
2. Clique em "Create API Key"
3. Copie a chave

**Modelos disponíveis:** `models/gemini-2.0-flash`, `models/gemini-2.5-flash`, `models/gemini-2.5-pro`

### AWS Bedrock
1. Acesse AWS Console → IAM
2. Crie Access Key em Security Credentials
3. Copie Access Key ID e Secret Access Key
4. Ative modelos no console do Bedrock

**Modelos disponíveis:** `anthropic.claude-3-sonnet-20240229-v1:0`, `anthropic.claude-3-haiku-20240307-v1:0`, `amazon.titan-text-express-v1`

## 🚀 Instalação

```bash
pip install -r requirements.txt
cp .env.example .env
# Edite .env com suas chaves
```

## 💻 Uso

```bash
python main.py
```

1. Escolha o LLM (1, 2, 3 ou 0 para sair)
2. Inicie uma conversa em modo chat
3. Digite suas mensagens e converse naturalmente
4. Digite `0` para **sair do chat, salvar o histórico** e voltar ao menu
5. Escolha outro LLM ou saia do programa

**Exemplo:**
```
=== CHAT ===

Você: Olá, estou com ansiedade
Assistente: [resposta com contexto do prompt]

Você: Como posso lidar com isso?
Assistente: [resposta considerando conversa anterior]

Você: 0
Histórico salvo: output/gemini/sessao_20251104_143022.json
Voltando ao menu...
```

## 📁 Histórico de Conversas

Todas as conversas são salvas automaticamente em:
```
output/
├── openai/
│   ├── sessao_20251104_143022.json
│   └── sessao_20251104_150315.json
├── bedrock/
│   └── sessao_20251104_144500.json
└── gemini/
    └── sessao_20251104_145200.json
```

**Formato do arquivo:**
```json
{
  "llm": "Gemini",
  "data": "2025-11-04 14:30:22",
  "artefato": "Assistente de Avaliação Psicológica",
  "historico": [
    {
      "role": "user",
      "content": "Sua pergunta aqui"
    },
    {
      "role": "assistant",
      "content": "Resposta do LLM aqui"
    }
  ]
}
```

## 📁 Estrutura

```
├── main.py              # Ponto de entrada
├── app/
│   ├── config.py        # Carrega .env
│   ├── factory.py       # Factory dos adapters
│   ├── prompt.json      # Seu artefato de prompt
│   └── adapters/
│       ├── base.py
│       ├── openai_adapter.py
│       ├── bedrock_adapter.py
│       └── gemini_adapter.py
├── output/              # Históricos salvos (criado automaticamente)
│   ├── openai/
│   ├── bedrock/
│   └── gemini/
└── requirements.txt
```

## ✏️ Personalizar Prompt

Edite `app/prompt.json`:

```json
{
  "nome": "Nome do artefato",
  "sistema": "Suas instruções aqui",
  "mensagem_exemplo": "Mensagem de teste"
}
```

## 📊 Exemplo de Configuração (.env)

```env
# OpenAI
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-3.5-turbo

# Google Gemini
GEMINI_API_KEY=AIza...
GEMINI_MODEL=models/gemini-2.0-flash

# AWS Bedrock
AWS_ACCESS_KEY_ID=AKIA...
AWS_SECRET_ACCESS_KEY=...
AWS_REGION=us-east-1
BEDROCK_MODEL_ID=anthropic.claude-3-sonnet-20240229-v1:0
```

## 🔍 Verificar Modelos Disponíveis

Para Gemini, rode:
```bash
python test_gemini.py
```