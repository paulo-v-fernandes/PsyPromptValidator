import time
from openai import OpenAI
from .base import BaseAdapter

class OpenAIAdapter(BaseAdapter):
    def __init__(self, config):
        super().__init__(config)
        self.client = OpenAI(api_key=config["api_key"])
        self.model = config["model"]
    
    def enviar(self, sistema, mensagem):
        inicio = time.time()
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": sistema},
                {"role": "user", "content": mensagem}
            ]
        )
        
        tempo = time.time() - inicio
        
        return (
            response.choices[0].message.content,
            {
                "tokens_total": response.usage.total_tokens,
                "tempo": round(tempo, 2)
            }
        )
    
    def enviar_chat(self, sistema, historico):
        inicio = time.time()
        
        mensagens = [{"role": "system", "content": sistema}] + historico
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=mensagens
        )
        
        tempo = time.time() - inicio
        
        return (
            response.choices[0].message.content,
            {
                "tokens_total": response.usage.total_tokens,
                "tempo": round(tempo, 2)
            }
        )