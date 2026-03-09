import json
import os

FILE_PATH = "historico.json"

def carregar_historico():
    """Lê o arquivo JSON se ele existir (Parte 5)."""
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_historico(historico):
    """Salva no JSON e aplica o limite de 10 mensagens (Parte 3)."""
    if len(historico) > 11:
        system_prompt = historico[0]
        ultimas_mensagens = historico[-10:]
        historico = [system_prompt] + ultimas_mensagens
    
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(historico, f, indent=4, ensure_ascii=False)
    return historico