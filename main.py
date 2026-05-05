class Memoria:
    def __init__(self):
        self.temperaturas = []
        self.acoes = []
        self.tempo_espera = 0
        self.step = 0

    def temperatura_subindo(self):
        # checa se a temp ta subindo pra ligar o ar antes
        if len(self.temperaturas) >= 2:
            return self.temperaturas[-1] > self.temperaturas[-2]
        return False


class AgenteTemperatura:
    # passando a memoria de fora pra não misturar responsabilidades (SOLID)
    def __init__(self, memoria, Td=25.0):
        self.Td = Td
        self.ligado = False
        self.memoria = memoria

    def perceber(self, ambiente):
        return {
            "Ta": ambiente["Ta"],
            "Td": self.Td,
            "ligado": self.ligado
        }

    def decidir(self, percepcao):
        Ta = percepcao["Ta"]

        if self.memoria.tempo_espera > 0:
            return "manter"

        tendencia_alta = self.memoria.temperatura_subindo()

        # liga se passou do limite ou se ta acima do ideal e esquentando
        if Ta > self.Td + 1 or (Ta > self.Td and tendencia_alta):
            if not self.ligado:
                return "ligar"
            return "manter"

        elif Ta <= self.Td:
            if self.ligado:
                return "desligar"
            return "manter"

        else:
            return "manter"

    def agir(self, ambiente):
        self.memoria.step += 1
        Ta = ambiente["Ta"]

        if self.memoria.tempo_espera > 0:
            self.memoria.tempo_espera -= 1
            resultado = {
                "step": self.memoria.step,
                "Ta": Ta,
                "acao": "aguardando",
                "ligado": self.ligado
            }
            self.memoria.acoes.append(resultado)
            return resultado

        percepcao = self.perceber(ambiente)

        # guarda no historico antes de tomar a decisao
        self.memoria.temperaturas.append(Ta)

        acao = self.decidir(percepcao)

        if acao == "ligar":
            self.ligado = True
            self.memoria.tempo_espera = 1
            
        elif acao == "desligar":
            self.ligado = False
            self.memoria.tempo_espera = 1

        resultado = {
            "step": self.memoria.step,
            "Ta": Ta,
            "acao": acao,
            "ligado": self.ligado
        }

        self.memoria.acoes.append(resultado)
        return resultado


# =========================
# TESTES
# =========================

def executar_cenario(nome, leituras):
    print(f"\n{'-'*50}")
    print(nome)
    print(f"Leituras: {leituras}")
    print(f"{'-'*50}")

    memoria_agente = Memoria()
    agente = AgenteTemperatura(memoria=memoria_agente)

    print(f"{'Step':>4} | {'Ta':>5} | {'Ação':<10} | {'Ligado'}")
    print("."*40)

    for Ta in leituras:
        ambiente = {"Ta": Ta}
        r = agente.agir(ambiente)
        print(f"{r['step']:>4} | {r['Ta']:>4}° | {r['acao']:<10} | {'Sim' if r['ligado'] else 'Não'}")


if __name__ == "__main__":

    executar_cenario(
        "Cenário 1 - Oscilação",
        [24.9, 25.1, 24.8, 25.2]
    )

    executar_cenario(
        "Cenário 2 - Calor extremo",
        [30, 32, 35]
    )

    executar_cenario(
        "Cenário 3 - Resfriamento gradual",
        [28, 27, 26, 25, 24]
    )