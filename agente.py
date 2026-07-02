import json
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from memoria import Memoria
from ferramentas import executar_ferramenta
from prompts import SYSTEM_PROMPT, montar_prompt_usuario

load_dotenv()

# Usa GOOGLE_API_KEY internamente (alguns fixes do SDK priorizam esse nome)
os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY", "")

cliente = genai.Client()

def extrair_json(texto: str) -> dict:
    """Extrai bloco JSON da resposta do LLM, mesmo se vier em markdown."""
    texto = texto.strip()
    if texto.startswith("```"):
        texto = texto.strip("`")
        if texto.startswith("json"):
            texto = texto[4:]
    try:
        inicio = texto.index("{")
        fim = texto.rindex("}") + 1
        return json.loads(texto[inicio:fim])
    except (ValueError, json.JSONDecodeError) as e:
        raise ValueError(f"Resposta inválida do LLM: {texto}") from e

def executar_agente(objetivo: str, max_steps: int = 10):
    memoria = Memoria()
    historico_chat = []

    print(f"\n🎯 Objetivo: {objetivo}")
    print("=" * 50)

    for step in range(1, max_steps + 1):
        print(f"\n🔄 Step {step}")

        prompt = montar_prompt_usuario(objetivo, memoria.obter_historico())
        historico_chat.append(
            types.Content(role="user", parts=[types.Part(text=prompt)])
        )

        resposta = cliente.models.generate_content(
            model="gemini-2.5-flash",
            contents=historico_chat,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.3,
            )
        )

        texto = resposta.text
        historico_chat.append(
            types.Content(role="model", parts=[types.Part(text=texto)])
        )

        try:
            decisao = extrair_json(texto)
        except ValueError as e:
            print(f"  ⚠️  {e}")
            break

        print(f"  💭 Pensamento: {decisao.get('pensamento', '')}")

        if decisao.get("finalizado"):
            print(f"\n✅ Tarefa concluída!")
            print(f"📋 Resposta final: {decisao.get('resposta_final', '')}")
            break

        acao = decisao.get("ação")
        params = decisao.get("parâmetros", {})

        if acao:
            print(f"  🔧 Executando: {acao}({params})")
            resultado = executar_ferramenta(acao, params)
            print(f"  📤 Resultado: {resultado}")
            memoria.adicionar_step(f"{acao}({params})", resultado)
        else:
            print("  ⚠️  Nenhuma ação retornada.")
            break
    else:
        print("\n⚠️  Limite de steps atingido.")

if __name__ == "__main__":
    objetivo = input("Digite o objetivo do agente: ")
    executar_agente(objetivo)