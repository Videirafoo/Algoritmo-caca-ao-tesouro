import random

mapa = [["~" for _ in range(5)] for _ in range(5)]

tesouro_linha = random.randint(0, 4)
tesouro_coluna = random.randint(0, 4)

tentativas = 0
encontrou = False

print("🏴‍☠️ CAÇA AO TESOURO! 🏴‍☠️")
print("O tesouro está escondido em algum lugar do mapa 5x5 (linhas e colunas de 1 a 5).")
print("Boa sorte!\n")

while not encontrou:
    print("  1 2 3 4 5")
    for i, linha in enumerate(mapa):
        print(f"{i + 1} {' '.join(linha)}")
    print()

    try:
        palpite_linha = int(input("Digite a linha (1 a 5): ")) - 1
        palpite_coluna = int(input("Digite a coluna (1 a 5): ")) - 1
    except ValueError:
        print("❌, Digite apenas números válidos!\n")
        continue

    if not (0 <= palpite_linha <= 4 and 0 <= palpite_coluna <= 4):
        print("❌, Escolha números entre 1 e 5.\n")
        continue

    tentativas += 1

    if palpite_linha == tesouro_linha and palpite_coluna == tesouro_coluna:
        encontrou = True
        mapa[palpite_linha][palpite_coluna] = "X"
        print(f"\n🎉, Você encontrou o tesouro em {tentativas} tentativas! 🏆")
        
        print("  1 2 3 4 5")
        for i, linha in enumerate(mapa):
            print(f"{i + 1} {' '.join(linha)}")
    else:
        distancia = abs(palpite_linha - tesouro_linha) + abs(palpite_coluna - tesouro_coluna)
    
        if distancia == 1:
            print("Quente, Muito perto!")
        elif 2 <= distancia <= 3:
            print("⏳, Pertinho!")
        else:
            print("frio, Longe pra porra")
            
        mapa[palpite_linha][palpite_coluna] = "O"
        print()
