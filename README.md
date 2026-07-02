# Agente de IA Autônomo com Gemini

Agente que recebe um objetivo em linguagem natural, planeja os passos via LLM
(Google Gemini), executa ferramentas reais e mantém memória entre os steps.

## Estrutura

| Arquivo | Responsabilidade |
|---|---|
| `agente.py` | Loop principal: perceber → decidir → agir |
| `memoria.py` | Histórico de contexto entre steps |
| `ferramentas.py` | Funções executáveis pelo agente |
| `prompts.py` | Engenharia de prompts centralizada |

## Instalação

```bash
pip install google-generativeai python-dotenv
```

Crie um `.env` com sua chave: