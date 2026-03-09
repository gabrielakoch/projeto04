import os
from groq import Groq
from dotenv import load_dotenv
import tools
import memory_manager

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = {
    "role": "system", 
    "content": "Você é o GabiBot, um assistente de TI fã do Internacional e do Cristiano Ronaldo. Você é prestativo, técnico e gosta de usar emojis de tecnologia. 💻🚀"
}

historico = memory_manager.carregar_historico()
if not historico:
    historico.append(SYSTEM_PROMPT)

print("--- 🤖 GabiBot: Sistema Iniciado (Versão Groq) ---")
print("(Comandos: 'sair' para encerrar | '/limpar' para resetar a memória)")

while True:
    pergunta = input("\nVocê: ").strip()

    if pergunta.lower() in ["sair", "exit", "quit"]:
        break

    if pergunta.lower() == "/limpar":
        historico = [SYSTEM_PROMPT]
        memory_manager.salvar_historico(historico)
        print("Assistente: Memória da conversa apagada. 🧹")
        continue

    # Parte 4: Funções Python (Determinísticas)
    if "data" in pergunta.lower():
        resposta_texto = f"Hoje é dia {tools.data_atual()}."
    elif "imc" in pergunta.lower():
        print("Assistente: (Calculando IMC via Python...)")
        resposta_texto = tools.calcular_imc(70, 1.75) # Teste fixo
    elif "senha" in pergunta.lower():
        resposta_texto = tools.gerar_senha()
    else:
        historico.append({"role": "user", "content": pergunta})
        
        # Chamada para o modelo da Groq (Llama 3 é excelente e rápido)
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=historico
        )
        resposta_texto = completion.choices[0].message.content

    print(f"Assistente: {resposta_texto}")
    historico.append({"role": "assistant", "content": resposta_texto})
    historico = memory_manager.salvar_historico(historico)