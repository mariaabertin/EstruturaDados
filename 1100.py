from collections import deque

movimentos = [
    (-2, -1), (-2, 1), (-1, -2), (-1, 2),
    (1, -2), (1, 2), (2, -1), (2, 1)
]

while True:
    try:
        inicio, fim = input().split()
    except EOFError:
        break

    X1 = ord(inicio[0]) - ord('a')
    Y1 = int(inicio[1]) - 1
    X2 = ord(fim[0]) - ord('a')
    Y2 = int(fim[1]) - 1

    fila = deque([(X1, Y1, 0)])
    numeros = {(X1, Y1)}

    while fila:
        X, Y, distancia = fila.popleft()
        if X == X2 and Y == Y2:
            break
        for dX, dY in movimentos:
            NX = X + dX
            NY = Y + dY

            if 0 <= NX < 8 and 0 <= NY < 8:
                if (NX, NY) not in numeros:
                    numeros.add((NX, NY))
                    fila.append((NX, NY, distancia + 1))

    print(f"To get from {inicio} to {fim} takes {distancia} knight moves.")
