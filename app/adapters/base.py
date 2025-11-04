from abc import ABC, abstractmethod

class BaseAdapter(ABC):
    def __init__(self, config):
        self.config = config
    
    @abstractmethod
    def enviar(self, sistema, mensagem):
        """Retorna (resposta, metadados)"""
        pass
    
    @abstractmethod
    def enviar_chat(self, sistema, historico):
        """Envia com histórico. Retorna (resposta, metadados)"""
        pass