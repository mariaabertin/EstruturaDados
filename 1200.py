class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

def inserir(raiz, valor):
    if raiz is None:
        return No(valor)
    
    if valor < raiz.valor:
        raiz.esquerda = inserir(raiz.esquerda, valor)
    elif valor > raiz.valor:
        raiz.direita = inserir(raiz.direita, valor)
    
    return raiz

def buscar(raiz, valor):
    if raiz is None:
        return False
    if raiz.valor == valor:
        return True
    if valor < raiz.valor:
        return buscar(raiz.esquerda, valor)
    return buscar(raiz.direita, valor)

def entrada(raiz, tipo, resultado):
    if raiz is None:
        return
    if tipo == "PREFIXA":
        resultado.append(raiz.valor)
    entrada(raiz.esquerda, tipo, resultado)
    if tipo == "INFIXA":
        resultado.append(raiz.valor)
    entrada(raiz.direita, tipo, resultado)
    if tipo == "POSFIXA":
        resultado.append(raiz.valor)
raiz = None

while True:
    try:
        caminho = input().strip()
    except EOFError:
        break
    if caminho[0] == "I":
        raiz = inserir(raiz, caminho[1])
    elif caminho[0] == "P":
        if buscar(raiz, caminho[1]):
            print(f"{caminho[1]} existe")
        else:
            print(f"{caminho[1]} nao existe")
    else:
        resultado = []
        entrada(raiz, caminho[0], resultado)
        print(" ".join(resultado))