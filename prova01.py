class No:
    def __init__(self, chave):
        self.chave = chave # Maria Clara Bertin Vieira Ferreira
        self.esq = None
        self.dir = None
        self.altura = 1  
# Maria Clara Bertin Vieira Ferreira
def altura(no):

    return no.altura if no else 0

def fator_balanceamento(no):
    if no is None: # Maria Clara Bertin Vieira Ferreira
        return 0
    return altura(no.esq) - altura(no.dir) # Maria Clara Bertin Vieira Ferreira

def atualizar_altura(no):
    no.altura = 1 + max(altura(no.esq), altura(no.dir))

def rotacao_direita(y):   # Maria Clara Bertin Vieira Ferreira
    x = y.esq
    t2 = x.dir # Maria Clara Bertin Vieira Ferreira
    x.dir = y
    y.esq = t2
    atualizar_altura(y)
    atualizar_altura(x)
    return x

def rotacao_esquerda(x): 
    y = x.dir
    t2 = y.esq
    y.esq = x
    x.dir = t2
    atualizar_altura(x)
    atualizar_altura(y)
    return y

def balancear(no):
    atualizar_altura(no)
    fb = fator_balanceamento(no)

    if fb > 1:
        if fator_balanceamento(no.esq) < 0:    
            no.esq = rotacao_esquerda(no.esq)
        return rotacao_direita(no) 

    if fb < -1:
        if fator_balanceamento(no.dir) > 0: 
            no.dir = rotacao_direita(no.dir)
        return rotacao_esquerda(no) 

    return no

def buscar(no, chave):
    while no is not None:
        if chave == no.chave:
            return True
        no = no.esq if chave < no.chave else no.dir
    return False

def inserir(no, chave):
    if no is None:
        return No(chave)
    if chave < no.chave:
        no.esq = inserir(no.esq, chave)
    elif chave > no.chave:
        no.dir = inserir(no.dir, chave)
    else:
        return no  
    return balancear(no)

def em_ordem(no, resultado):
    if no is not None:
        em_ordem(no.esq, resultado)
        resultado.append(no.chave)
        em_ordem(no.dir, resultado)

def esta_balanceada(no):
    if no is None:
        return True
    if abs(fator_balanceamento(no)) > 1:
        return False
    return esta_balanceada(no.esq) and esta_balanceada(no.dir)

def main():
    n = int(input())
    codigos = []
    while len(codigos) < n:
        codigos.extend(int(x) for x in input().split())
    codigos = codigos[:n]

    raiz = None
    total = 0
    for codigo in codigos:
        if not buscar(raiz, codigo): 
            raiz = inserir(raiz, codigo)
            total += 1

    resultado = []
    em_ordem(raiz, resultado)

    print("Produtos organizados em ordem:")
    print(" ".join(str(x) for x in resultado))
    print()
    print("Altura da árvore:", altura(raiz))
    print("Total de nós inseridos:", total)
    print("Árvore balanceada:", "Sim" if esta_balanceada(raiz) else "Não")

main()