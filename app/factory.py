from app.adapters.openai_adapter import OpenAIAdapter
from app.adapters.bedrock_adapter import BedrockAdapter
from app.adapters.gemini_adapter import GeminiAdapter

def factory_adapter(nome, config):
    adapters = {
        "openai": OpenAIAdapter,
        "bedrock": BedrockAdapter,
        "gemini": GeminiAdapter,
    }
    
    if nome not in adapters:
        raise ValueError(f"LLM {nome} não existe")
    
    return adapters[nome](config[nome])