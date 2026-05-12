import random
import time

# Criando a funçâo de tempo

def timer_debate(segundos):

    for i in range(segundos, 0, -1):
        print(f"Tempo restante: {i} segundos", end="\r")
        time.sleep(1)

    print("\nTempo de debate encerrado!")


# Criação das cartas de identidade

cartas_identidade = [
    "Mediador",
    "Empático",
    "Criativo",
    "Observador"
]


# Criando a classe jogador

class Jogador:

# Cores disponíveis para os jogadores escolherem antes de iniciar o jogo.

    cores_disponiveis = {
        "AMARELO",
        "LARANJA",
        "AZUL",
        "VERMELHO"
    }

    def __init__(self, nome, cor, identidade):

# Condição para verificar se a cor escolhida pelo jogador é válida ou nâo.

        if cor not in Jogador.cores_disponiveis:
              raise ValueError(f"Cor {cor} inválida. Escolha entre: {', '.join(Jogador.cores_disponiveis)}")

        """nota: o raise é utilizado para lançar uma exceção personalizada, nesse caso, se a
        cor escolhida pelo jogador não estiver na lista de cores disponíveis, uma mensagem de erro será exibida indicando as opções válidas."""

        self.nome = nome
        self.cor = cor
        self.identidade = identidade
        self.pontos = 0
        self.fase = "EU"
        self.posicao = 0

# self serve para referenciar o próprio objeto.


# Adicionando sistema de pontuação

    def adicionar_pontos(self, pontos):
        self.pontos += pontos
        self.atualizar_fase()


# Atualizar fase conforme os pontos obtidos pelo jogador durante o jogo.

    def atualizar_fase(self):
        
        if self.pontos >= 35:
            self.fase = "CONVIVÊNCIA FINAL"

        elif self.pontos >= 24:
            self.fase = "COLETIVO"
        
        elif self.pontos >= 14:
            self.fase = "SOCIEDADE"

        elif self.pontos >= 6:
            self.fase = "OUTRO"

        else:
            self.fase = "EU"


# Exibir status do jogador

    def mostrar_status(self):
        print("*************************************")
        print(f"Jogador: {self.nome}")
        print(f"Cor: {self.cor}")
        print(f"Pontos: {self.pontos}")
        print(f"Fase: {self.fase}")
        print(f"identidade: {self.identidade}")
        print("*************************************")


# Criaçâo das cartas do jogo

cartas_eu = [
    "Você ouviu alguém com atenção.",
    "Você reconheceu um erro e pediu desculpas.",
    "Você ajudou alguém sem receber nada em troca.",
    "Você precisou tomar uma decisão difícil.",
    "Você resolveu um conflito com calma."
]

cartas_outro = [
    "Converse com outro jogador sobre respeito.",
    "Ajude outro jogador em uma situação difícil.",
    "Escolha um jogador para compartilhar uma experiência.",
    "Explique algo importante para outro participante.",
    "Faça um elogio sincero para outro jogador."
]

cartas_sociedade = [
    "Todos devem criar uma solução coletiva.",
    "Debatam um problema social.",
    "Criem juntos uma regra de convivência.",
    "Todos devem colaborar para resolver um conflito.",
    "Debatam como melhorar o ambiente escolar."
]

cartas_eventos = [
    "Evento: todos ganham +1 ponto.",
    "Evento: escolha um jogador para ganhar +2 pontos.",
    "Evento: todos participam de um mini debate.",
    "Evento: todos devem colaborar em grupo.",
    "Evento: um jogador ajuda outro participante."
]


# Criação de funções

def escolher_monte():

    print("\nEscolha um monte:")
    print("1 - EU")
    print("2 - OUTRO")
    print("3 - SOCIEDADE")
    print("4 - EVENTOS")
    
    escolha = input("Digite o número do monte: ")

    return escolha


def puxar_carta(escolha):

    if escolha == "1":
        return random.choice(cartas_eu), 1
    elif escolha == "2":
        return random.choice(cartas_outro), 2
    elif escolha == "3":
        return random.choice(cartas_sociedade), 3
    elif escolha == "4":
        return random.choice(cartas_eventos), 1
    else:
        print("Escolha inválida.")
        return "Nada", 0


def verificar_final(jogadores):

    for jogador in jogadores:
        if jogador.pontos < 35:
            return False

    return True


def mostrar_rankings(jogadores):

    print("\n************************************")
    print("RANKING FINAL DOS JOGADORES")
    print("**************************************")

    ranking = sorted(
        jogadores,
        key=lambda jogador: jogador.pontos,
        reverse=True
    )

    posicao = 1

    for jogador in ranking:

        print(
            f"{posicao}º - "
            f"{jogador.nome} | "
            f"{jogador.pontos} pontos | "
            f"{jogador.fase}"
        )

        posicao += 1


def mostrar_tabuleiro(jogadores):

    tamanho = 10
    tabuleiro = ["-"] * tamanho

    for jogador in jogadores:

        pos = jogador.posicao

        if pos >= tamanho:
            pos = tamanho - 1

        tabuleiro[pos] = jogador.nome[0].upper()

    print("\nTABULEIRO:")
    print(" ".join(tabuleiro))


# Criação dos jogadores

jogadores = []
cores_usadas = []
identidades_usadas = []

for i in range(4):

    print("\n******************************")
    print(f"CRIAÇÃO DO JOGADOR {i + 1}")
    print("********************************")

    nome = input("Nome do jogador: ")

    print("\nCores disponíveis:")

    for cor in Jogador.cores_disponiveis:
        if cor not in cores_usadas:
            print(f"- {cor}")

    cor = input("\nEscolha uma cor: ").upper()

    while cor not in Jogador.cores_disponiveis or cor in cores_usadas:
        print("\nCor inválida ou já escolhida.")
        cor = input("Escolha outra cor: ").upper()

    cores_usadas.append(cor)

    identidades_disponiveis = [
        i for i in cartas_identidade if i not in identidades_usadas
    ]

    identidade_sorteada = random.choice(identidades_disponiveis)
    identidades_usadas.append(identidade_sorteada)

    print(f"\nCarta de Identidade: {identidade_sorteada}")

    jogadores.append(Jogador(nome, cor, identidade_sorteada))


# Ordem aleatória dos jogadores

# random.shuffle é uma função da biblioteca random que embaralha os elementos de uma lista de forma aleatória.  

random.shuffle(jogadores)

print("\n================================")
print("ORDEM DOS JOGADORES")
print("================================")

for i, jogador in enumerate(jogadores):
    print(f"{i + 1}º - {jogador.nome}")


# Loop principal do jogo

jogo_ativo = True

while jogo_ativo:

    for jogador in jogadores:

        print("\n**********************************")
        print(f"VEZ DE: {jogador.nome}")
        print("************************************")

        jogador.mostrar_status()

        mostrar_tabuleiro(jogadores)

        escolha = escolher_monte()

        carta, pontos = puxar_carta(escolha)

        print("\n************************************")
        print("CARTA SORTEADA")
        print("**************************************")
        print(carta)

        timer_debate(5)

        jogador.adicionar_pontos(pontos)
        jogador.posicao += pontos

        print(f"{jogador.nome} ganhou {pontos} ponto(s).")

        jogador.mostrar_status()

        if verificar_final(jogadores):

            print("\n************************************")
            print("TODOS OS JOGADORES ALCANÇARAM")
            print("A CONVIVÊNCIA FINAL!")
            print("**************************************")

            jogo_ativo = False
            break

# O final do infinito horizonete

mostrar_rankings(jogadores)

print("\n************************************")
print("RECONHECIMENTOS")
print("**************************************")

campeao = max(jogadores, key=lambda jogador: jogador.pontos)

print(f"{campeao.nome} com {campeao.pontos} pontos.")

print("\nFIM DE JOGO.")