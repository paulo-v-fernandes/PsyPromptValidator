import time
import google.generativeai as genai
from .base import BaseAdapter

class GeminiAdapter(BaseAdapter):
    def __init__(self, config):
        super().__init__(config)
        genai.configure(api_key=config["api_key"])
        self.model_name = config["model"]
    
    def enviar(self, sistema, mensagem):
        inicio = time.time()
        
        model = genai.GenerativeModel(self.model_name)
        prompt_completo = f"{sistema}\n\n{mensagem}"
        
        response = model.generate_content(prompt_completo)
        tempo = time.time() - inicio
        
        return (
            response.text,
            {
                "tokens_total": 0,
                "tempo": round(tempo, 2)
            }
        )
    
    def enviar_chat(self, sistema, historico):
        inicio = time.time()
        
        model = genai.GenerativeModel(
            self.model_name,
            system_instruction=sistema
        )
        
        # Converte histórico para formato Gemini
        chat = model.start_chat(history=[])
        
        for msg in historico[:-1]:  # Todas menos a última
            if msg["role"] == "user":
                chat.send_message(msg["content"])
        
        # Envia última mensagem
        ultima = historico[-1]["content"]
        response = chat.send_message(ultima)
        
        tempo = time.time() - inicio
        
        return (
            response.text,
            {
                "tokens_total": 0,
                "tempo": round(tempo, 2)
            }
        )