import json
import time
import boto3
from .base import BaseAdapter

class BedrockAdapter(BaseAdapter):
    def __init__(self, config):
        super().__init__(config)
        self.client = boto3.client(
            'bedrock-runtime',
            region_name=config["region"],
            aws_access_key_id=config["access_key"],
            aws_secret_access_key=config["secret_key"]
        )
        self.model_id = config["model_id"]
    
    def enviar(self, sistema, mensagem):
        inicio = time.time()
        
        body = json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 2000,
            "system": sistema,
            "messages": [{"role": "user", "content": mensagem}]
        })
        
        response = self.client.invoke_model(
            modelId=self.model_id,
            body=body
        )
        
        tempo = time.time() - inicio
        result = json.loads(response['body'].read())
        
        return (
            result["content"][0]["text"],
            {
                "tokens_total": result["usage"]["input_tokens"] + result["usage"]["output_tokens"],
                "tempo": round(tempo, 2)
            }
        )
    
    def enviar_chat(self, sistema, historico):
        inicio = time.time()
        
        body = json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 2000,
            "system": sistema,
            "messages": historico
        })
        
        response = self.client.invoke_model(
            modelId=self.model_id,
            body=body
        )
        
        tempo = time.time() - inicio
        result = json.loads(response['body'].read())
        
        return (
            result["content"][0]["text"],
            {
                "tokens_total": result["usage"]["input_tokens"] + result["usage"]["output_tokens"],
                "tempo": round(tempo, 2)
            }
        )