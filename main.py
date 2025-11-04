import json
import os
from datetime import datetime
from app.factory import factory_adapter
from app.config import carregar_config

def salvar_historico(llm_nome, historico, prompt_data):
    """Salva o histórico da conversa"""
    # Cria diretório se não existir
    pasta = f"output/{llm_nome.lower()}"
    os.makedirs(pasta, exist_ok=True)
    
    # Nome do arquivo com timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    arquivo = f"{pasta}/sessao_{timestamp}.json"
    
    # Dados para salvar
    dados = {
        "llm": llm_nome,
        "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "artefato": prompt_data["nome"],
        "historico": historico
    }
    
    # Salva
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
    
    print(f"\nHistórico salvo: {arquivo}")

def modo_chat(adapter, prompt_data, llm_nome):
    """Modo de conversa contínua"""
    print("\n=== CHAT (digite '0' para sair e voltar ao menu) ===\n")
    
    historico = []
    sistema = prompt_data["sistema"]
    
    while True:
        mensagem = input("Você: ").strip()
        
        if mensagem == "0":
            if historico:
                salvar_historico(llm_nome, historico, prompt_data)
            print("\nVoltando ao menu...\n")
            break
        
        if not mensagem:
            continue
        
        historico.append({"role": "user", "content": mensagem})
        
        print("\n⏳ Pensando...\n")
        
        try:
            resposta, meta = adapter.enviar_chat(sistema, historico)
            historico.append({"role": "assistant", "content": resposta})
            
            print(f"Assistente: {resposta}")
            print(f"\n[Tokens: {meta.get('tokens_total', 0)} | Tempo: {meta.get('tempo', 0)}s]\n")
        except Exception as e:
            print(f"❌ Erro: {e}\n")
            historico.pop()  # Remove última mensagem do usuário em caso de erro

def main():
    # Carrega prompt
    with open("app/prompt.json", "r", encoding="utf-8") as f:
        prompt_data = json.load(f)
    
    config = carregar_config()
    
    while True:
        # Menu LLM
        print("=== TESTE DE ARTEFATO DE PROMPT ===")
        print("1. OpenAI")
        print("2. Bedrock")
        print("3. Gemini")
        print("0. Sair")
        
        escolha = input("\nEscolha o LLM: ").strip()
        
        if escolha == "0":
            print("\nAté logo!")
            break
        
        llm_map = {"1": ("openai", "OpenAI"), "2": ("bedrock", "Bedrock"), "3": ("gemini", "Gemini")}
        
        if escolha not in llm_map:
            print("\nOpção inválida!\n")
            continue
        
        llm, llm_nome = llm_map[escolha]
        
        try:
            # Cria adapter
            adapter = factory_adapter(llm, config)
            
            # Inicia chat
            modo_chat(adapter, prompt_data, llm_nome)
            
        except Exception as e:
            print(f"\n❌ Erro ao inicializar {llm_nome}: {e}\n")

if __name__ == "__main__":
    main()