# 🤖 Agente de IA Autônomo 

Agente em Python que recebe um objetivo em linguagem natural, planeja os passos
via LLM (Google Gemini API), executa ferramentas reais (busca, arquivo, cálculo)
e mantém memória entre os steps. Projeto pessoal para explorar engenharia de
prompts e arquitetura de agentes autônomos (padrão ReAct).

## Estrutura

| Arquivo | Responsabilidade |
|---|---|
| `agente.py` | Loop principal: perceber → decidir via LLM → agir |
| `memoria.py` | Histórico de contexto entre os steps |
| `ferramentas.py` | Funções executáveis (busca, arquivo, cálculo) |
| `prompts.py` | Engenharia de prompts centralizada |

## Instalação

```bash
git clone https://github.com/eduardoegandra/AgenteIA.git
cd AgenteIA
pip install -r requirements.txt
```

Crie um `.env` com sua chave da [Gemini API](https://aistudio.google.com/app/apikey):


## Decisões de Design

- **Padrão ReAct**: ciclo Pensamento → Ação → Observação a cada step (base de LangChain/AutoGPT)
- **Memória acumulativa**: cada ação/resultado é salvo e reinjetado no próximo prompt
- **Saída em JSON**: força respostas estruturadas do LLM, evitando ambiguidade
- **Ferramentas extensíveis**: basta registrar novas funções em `ferramentas.py`
- **Limite de steps**: evita loops infinitos se o LLM não sinalizar conclusão


## Tecnologias

Python 3.11 · Google Gemini API (`google-genai`) · python-dotenv
