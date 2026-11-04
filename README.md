# Trabalho de Algoritmo — Caça ao Tesouro

Trabalho acadêmico em Python desenvolvido por **Videirafoo**.
O jogador procura um tesouro escondido aleatoriamente em um mapa de **5 × 5**.

## Como funciona

- Informe uma linha e uma coluna entre **1 e 5**.
- O programa mostra dicas de proximidade após cada palpite incorreto.
- `~` representa uma posição ainda não marcada, `O` um erro e `X` o tesouro.
- Ao encontrar o tesouro, o jogo exibe o total de tentativas.
- Entradas inválidas não aumentam o contador; palpites válidos repetidos contam novamente.

As dicas usam a distância entre as coordenadas:
`abs(linha - tesouro_linha) + abs(coluna - tesouro_coluna)`.
Distância 1: muito perto; de 2 a 3: pertinho; a partir de 4: longe.

## Conceitos de Algoritmos

Matrizes, listas por compreensão, variáveis, números aleatórios, entrada e saída,
conversão de tipos, validação com `try/except`, condicionais e laços `while` e `for`.

## Executar no VS Code

Requisito: **Python 3**. Validado com Python **3.12.10**.
Usa apenas a biblioteca padrão; não precisa instalar pacotes.

```bash
git clone https://github.com/Videirafoo/trabalho-de-algoritmo-caca-ao-tesouro.git
cd trabalho-de-algoritmo-caca-ao-tesouro
code .
python -X utf8 "jogo_caça_tesouro.py"
```

Execute no terminal integrado do VS Code. Para interromper uma partida, pressione **Ctrl+C**.

## Arquivos

- [jogo_caça_tesouro.py](./jogo_caça_tesouro.py): código original do trabalho.
- `README.md`: apresentação e instruções de execução.
- `.gitignore`: evita versionar arquivos temporários do Python e do editor.

## Validação da publicação — 04/11/2026

Sintaxe válida e **9 cenários aprovados**: vitória imediata, palpite distante,
dica de muito perto, dica intermediária, linha não numérica, coluna não numérica,
valores fora de 1 a 5, palpite repetido e busca completa pelas 25 posições.
Os cenários foram executados com entradas e sorteio controlados, sem alterar o código original.
