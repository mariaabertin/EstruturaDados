class Fila:
    def __init__(self):
        self.itens = [] # Maria Clara Bertin Vieira Ferreira
        self.inicio = 0

    def enfileirar(self, x):
        self.itens.append(x) # Maria Clara Bertin Vieira Ferreira
    def desenfileirar(self):
        x = self.itens[self.inicio]
        self.inicio += 1
        return x

    def vazia(self): # Maria Clara Bertin Vieira Ferreira
        return self.inicio >= len(self.itens)
# Maria Clara Bertin Vieira Ferreira
class Grafo:
    def __init__(self):
        self.adj = {}

    def adicionar_vertice(self, v): # Maria Clara Bertin Vieira Ferreira
        if v not in self.adj:
            self.adj[v] = [] # Maria Clara Bertin Vieira Ferreira

    def adicionar_aresta(self, a, b):
        self.adicionar_vertice(a)
        self.adicionar_vertice(b)
        self.adj[a].append(b)
        self.adj[b].append(a)

    def bfs(self, origem, destino):
        if origem not in self.adj or destino not in self.adj:
            return None
        visitados = {origem}
        fila = Fila()               
        fila.enfileirar(origem)
        pai = {origem: None}  
        while not fila.vazia():
            atual = fila.desenfileirar()
            if atual == destino:
                break
            for viz in self.adj[atual]:
                if viz not in visitados:
                    visitados.add(viz)
                    pai[viz] = atual
                    fila.enfileirar(viz)
        if destino not in pai:
            return None
        caminho = []
        v = destino
        while v is not None:
            caminho.append(v)
            v = pai[v]
        caminho.reverse()
        return caminho

def main():
    v, e = map(int, input().split())
    grafo = Grafo()
    for _ in range(e):
        a, b = input().split()
        grafo.adicionar_aresta(a, b)
    origem, destino = input().split()
    caminho = grafo.bfs(origem, destino)
    if caminho is None:
        print("Não existe rota disponível")
    else:
        print("Menor caminho encontrado:")
        print(" ".join(caminho))
        print()
        print("Quantidade de conexões:", len(caminho) - 1)

main()