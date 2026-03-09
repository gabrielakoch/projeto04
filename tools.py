import datetime
import random
import string

def data_atual():
    """Retorna a data de hoje formatada."""
    return datetime.date.today().strftime("%d/%m/%Y")

def calcular_imc(peso, altura):
    """Calcula o IMC e retorna o status de saúde."""
    # IMC = peso / altura²
    imc = peso / (altura ** 2)
    if imc < 18.5: status = "Abaixo do peso"
    elif imc < 25: status = "Peso normal"
    else: status = "Sobrepeso"
    return f"O cálculo resultou em um IMC de {imc:.2f} ({status})."

def gerar_senha(tamanho=12):
    """Gera uma senha aleatória segura."""
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return f"Sua nova senha segura é: {senha}"