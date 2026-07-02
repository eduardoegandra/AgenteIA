SYSTEM_PROMPT = """
Você é um agente autônomo de IA. Seu objetivo é receber uma tarefa em linguagem natural
e planejá-la em passos executáveis.

Para cada step, responda SEMPRE em JSON com este formato:
{
  "pensamento": "o que você está raciocínando",
  "ação": "nome_da_ferramenta",
  "parâmetros": {"chave": "valor"},
  "finalizado": false
}

Se a tarefa estiver concluída, use:
{
  "pensamento": "tarefa concluída",
  "ação": null,
  "parâmetros": {},
  "finalizado": true,
  "resposta_final": "resumo do que foi feito"
}

Ferramentas disponíveis:
- buscar_web(query: str) → retorna resultado simulado de busca
- ler_arquivo(caminho: str) → lê conteúdo de um arquivo local
- escrever_arquivo(caminho: str, conteudo: str) → escreve em arquivo
- calcular(expressao: str) → avalia expressão matemática
"""

def montar_prompt_usuario(objetivo: str, historico: list) -> str:
    histórico_str = "\n".join(
        [f"Step {i+1}: {h}" for i, h in enumerate(historico)]
    )
    return f"""
Objetivo: {objetivo}

Histórico de ações já executadas:
{histórico_str if histórico_str else 'Nenhuma ação ainda.'}

Qual é o próximo passo?
"""