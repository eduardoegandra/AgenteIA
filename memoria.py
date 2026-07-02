class Memoria:
    def __init__(self):
        self.historico: list[str] = []
        self.contexto_completo: list[dict] = []

    def adicionar_step(self, acao: str, resultado: str):
        entrada = f"Ação: {acao} | Resultado: {resultado}"
        self.historico.append(entrada)
        self.contexto_completo.append({
            "acao": acao,
            "resultado": resultado
        })

    def obter_historico(self) -> list[str]:
        return self.historico

    def resumo(self) -> str:
        return "\n".join(self.historico)

    def limpar(self):
        self.historico = []
        self.contexto_completo = []