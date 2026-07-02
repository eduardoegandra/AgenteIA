import os
import ast

def buscar_web(query: str) -> str:
    # Simulação — integre com SerpAPI ou DuckDuckGo real depois
    return f"[Resultado simulado para '{query}']: Informação relevante encontrada sobre o tema."

def ler_arquivo(caminho: str) -> str:
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Erro: arquivo '{caminho}' não encontrado."

def escrever_arquivo(caminho: str, conteudo: str) -> str:
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(conteudo)
        return f"Arquivo '{caminho}' escrito com sucesso."
    except Exception as e:
        return f"Erro ao escrever: {e}"

def calcular(expressao: str) -> str:
    try:
        resultado = eval(ast.literal_eval(f'"{expressao}"'))
        return str(resultado)
    except Exception:
        try:
            resultado = eval(expressao)
            return str(resultado)
        except Exception as e:
            return f"Erro no cálculo: {e}"

FERRAMENTAS_DISPONIVEIS = {
    "buscar_web": buscar_web,
    "ler_arquivo": ler_arquivo,
    "escrever_arquivo": escrever_arquivo,
    "calcular": calcular,
}

def executar_ferramenta(nome: str, parametros: dict) -> str:
    if nome not in FERRAMENTAS_DISPONIVEIS:
        return f"Ferramenta '{nome}' não encontrada."
    try:
        return FERRAMENTAS_DISPONIVEIS[nome](**parametros)
    except TypeError as e:
        return f"Parâmetros inválidos para '{nome}': {e}"