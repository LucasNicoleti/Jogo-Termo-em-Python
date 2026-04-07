import random
import sys

palavras = [
    "amigo", "feliz", "sonho", "canto", "pente", "botas", "vento", "lapis", "copas", "tinta",
    "folha", "doido", "gente", "noite", "chuva", "dedos", "brisa", "areia", "lindo", "tocar",
    "moeda", "tigre", "leoes", "navio", "fruta", "serra", "casal", "bicho", "grato", "coisa",
    "limpo", "roupa", "ficar", "volta", "cesta", "gosto", "bonde", "carro", "sabor", "manga",
    "lenda", "barco", "longe", "fatos", "cores", "passo", "bater", "chave", "praia", "junto",
    "fomos", "quase", "vidas", "tarde", "nuvem", "pular", "lapso", "ordem", "calor", "safra",
    "turma", "besta", "ouvir", "fases", "botar", "risco", "ferro", "touro", "dente", "amora",
    "borda", "lutar", "cervo", "vazio", "tente", "repor", "atuar", "girar", "vagar", "rolar",
    "caixa", "ousar", "fugir", "aluno", "perda", "preco", "raiva", "folga", "troca", "sente",
    "sabia", "curto", "bravo", "claro", "pombo", "velho", "digna", "santo", "baixa", "trapo"
]
palavradodia = random.choice(palavras).upper()

print('='*10,'Adivinhe a Palavra do Dia','='*10)
while True:
    tentativas_max = 5
    tentativax = 1

    for tentativa in range(tentativas_max):
        tentativa1 = input('TENTATIVA {}: '.format(tentativax)).upper().strip()
        tentativax += 1
        if tentativa1 == palavradodia:
            print('\033[1;97;102m{}\033[1;0m\nVocê Acertou em {} tentativa(s)!!!'.format(tentativa1, tentativax-1), end=" ")
            sys.exit()
        else:
            for i in range(len(tentativa1)):
                if tentativa1[i] == palavradodia[i]:
                    print('\033[1;97;102m{}\033[1;0m'.format(tentativa1[i]), end=" ")

                elif tentativa1[i] in palavradodia:
                    print('\033[1;97;103m{}\033[1;0m'.format(tentativa1[i]), end=" ")

                else:
                    print('\033[1;97;40m{}\033[1;0m'.format(tentativa1[i]), end=" ")
            print()
    else:
        print('='*10,'Suas Tentativas Acabaram, a palavra era: {}'.format(palavradodia),'='*10)
        sys.exit()
