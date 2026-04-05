# =============================================================================
# LISTAS (ARRAYS) EM PYTHON
# OBJETIVO: Aprender a criar e manipular listas em Python.
# =============================================================================

# O que é uma Lista?
# Uma lista é uma coleção ORDENADA e MUTÁVEL de itens.
# Em outras linguagens pode ser chamada de "array".
# Em Python, uma lista pode guardar itens de tipos diferentes.
# Listas são definidas com colchetes [ ] e os itens são separados por vírgula.

# =============================================================================
# 1. CRIANDO LISTAS
# =============================================================================

print("=" * 45)
print("1. CRIANDO LISTAS")
print("=" * 45)

# Lista vazia
lista_vazia = []
print(f"\nLista vazia: {lista_vazia}")

# Lista de números inteiros
numeros = [10, 20, 30, 40, 50]
print(f"Lista de números: {numeros}")

# Lista de strings (textos)
nomes = ["Ana", "Bruno", "Carlos", "Diana"]
print(f"Lista de nomes: {nomes}")

# Lista mista (tipos diferentes)
mista = ["Python", 3, True, 3.14]
print(f"Lista mista: {mista}")

# Lista de listas (lista aninhada / matriz)
matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(f"Matriz (lista de listas): {matriz}")

# =============================================================================
# 2. ACESSANDO ITENS (ÍNDICES)
# =============================================================================

print("\n" + "=" * 45)
print("2. ACESSANDO ITENS — ÍNDICES")
print("=" * 45)

# Em Python, os índices começam em 0!
# lista:   ["Ana", "Bruno", "Carlos", "Diana"]
# índice:     0       1        2         3

cores = ["vermelho", "verde", "azul", "amarelo", "roxo"]
print(f"\nLista de cores: {cores}")

print(f"\nPrimeiro item  (índice  0): {cores[0]}")
print(f"Segundo item   (índice  1): {cores[1]}")
print(f"Último item    (índice -1): {cores[-1]}")   # Índice negativo: conta do final
print(f"Penúltimo item (índice -2): {cores[-2]}")

# Acessando item de lista aninhada
print(f"\nMatriz[1][2] (linha 1, coluna 2): {matriz[1][2]}")  # Resultado: 6

# =============================================================================
# 3. FATIAMENTO (SLICING)
# =============================================================================

print("\n" + "=" * 45)
print("3. FATIAMENTO — SLICING")
print("=" * 45)

# Slicing permite pegar um pedaço da lista
# Sintaxe: lista[inicio:fim:passo]  (o item do índice 'fim' NÃO é incluído)

letras = ["a", "b", "c", "d", "e", "f", "g"]
print(f"\nLista: {letras}")

print(f"\nlista[1:4]   → {letras[1:4]}")    # Do índice 1 ao 3
print(f"lista[:3]    → {letras[:3]}")        # Do início até o índice 2
print(f"lista[4:]    → {letras[4:]}")        # Do índice 4 até o final
print(f"lista[::2]   → {letras[::2]}")       # De 2 em 2 (passo 2)
print(f"lista[::-1]  → {letras[::-1]}")      # Lista invertida

# =============================================================================
# 4. MÉTODOS PRINCIPAIS DE LISTAS
# =============================================================================

print("\n" + "=" * 45)
print("4. MÉTODOS DE LISTAS")
print("=" * 45)

frutas = ["maçã", "banana", "laranja"]
print(f"\nLista inicial: {frutas}")

# .append() → Adiciona um item ao FINAL da lista
frutas.append("uva")
print(f"\n.append('uva')      → {frutas}")

# .insert(índice, item) → Insere um item em uma posição específica
frutas.insert(1, "manga")
print(f".insert(1, 'manga') → {frutas}")

# .extend() → Junta outra lista ao final
frutas.extend(["melão", "abacaxi"])
print(f".extend([...])      → {frutas}")

# .remove(item) → Remove o primeiro item com o valor especificado
frutas.remove("banana")
print(f".remove('banana')   → {frutas}")

# .pop(índice) → Remove e RETORNA o item no índice (padrão: último)
removido = frutas.pop()
print(f".pop()              → removeu '{removido}', lista: {frutas}")

removido_idx = frutas.pop(0)
print(f".pop(0)             → removeu '{removido_idx}', lista: {frutas}")

# .sort() → Ordena a lista em ordem crescente (altera a lista original)
numeros_bagunca = [5, 2, 8, 1, 9, 3]
numeros_bagunca.sort()
print(f"\n.sort()             → {numeros_bagunca}")

# .sort(reverse=True) → Ordena em ordem decrescente
numeros_bagunca.sort(reverse=True)
print(f".sort(reverse=True) → {numeros_bagunca}")

# .reverse() → Inverte a ordem da lista (não ordena, só vira ao contrário)
numeros_bagunca.reverse()
print(f".reverse()          → {numeros_bagunca}")

# .index(item) → Retorna o índice da primeira ocorrência do item
letras2 = ["a", "b", "c", "b", "d"]
print(f"\n.index('b') na lista {letras2} → {letras2.index('b')}")

# .count(item) → Conta quantas vezes o item aparece na lista
print(f".count('b') na lista {letras2} → {letras2.count('b')}")

# .copy() → Cria uma cópia independente da lista
original = [1, 2, 3]
copia = original.copy()
copia.append(4)
print(f"\n.copy(): original={original}, cópia={copia}")  # Original não foi alterado!

# .clear() → Remove TODOS os itens da lista
temp = [1, 2, 3]
temp.clear()
print(f".clear()            → {temp}")

# =============================================================================
# 5. FUNÇÕES ÚTEIS COM LISTAS
# =============================================================================

print("\n" + "=" * 45)
print("5. FUNÇÕES ÚTEIS")
print("=" * 45)

valores = [4, 7, 1, 9, 3, 6]
print(f"\nLista: {valores}")

print(f"\nlen(lista)   → quantidade de itens : {len(valores)}")
print(f"sum(lista)   → soma dos itens       : {sum(valores)}")
print(f"max(lista)   → maior valor          : {max(valores)}")
print(f"min(lista)   → menor valor          : {min(valores)}")
print(f"sorted(lista)→ retorna nova lista ord: {sorted(valores)}")
print(f"(original permanece intacto)         : {valores}")

# =============================================================================
# 6. VERIFICANDO SE UM ITEM EXISTE NA LISTA
# =============================================================================

print("\n" + "=" * 45)
print("6. VERIFICANDO EXISTÊNCIA DE ITENS")
print("=" * 45)

animais = ["gato", "cachorro", "peixe", "coelho"]
print(f"\nLista: {animais}")

# Usando 'in' e 'not in'
print(f"\n'gato' in animais     → {'gato' in animais}")
print(f"'papagaio' in animais → {'papagaio' in animais}")
print(f"'peixe' not in animais→ {'peixe' not in animais}")

# =============================================================================
# 7. PERCORRENDO LISTAS COM FOR
# =============================================================================

print("\n" + "=" * 45)
print("7. PERCORRENDO LISTAS")
print("=" * 45)

notas = [8.5, 7.0, 9.0, 6.5, 10.0]
total = 0

print("\n-- Notas dos alunos --")
for i, nota in enumerate(notas, start=1):
    print(f"  Aluno {i}: {nota}")
    total += nota

media = total / len(notas)
print(f"\nMédia da turma: {media:.1f}")

# =============================================================================
# 8. LIST COMPREHENSION (FORMA COMPACTA DE CRIAR LISTAS)
# =============================================================================

print("\n" + "=" * 45)
print("8. LIST COMPREHENSION")
print("=" * 45)

# Forma tradicional: criar lista de quadrados com for
quadrados_normal = []
for n in range(1, 6):
    quadrados_normal.append(n ** 2)
print(f"\nQuadrados (forma normal)      : {quadrados_normal}")

# Forma compacta com List Comprehension: [expressão for item in sequência]
quadrados_compr = [n ** 2 for n in range(1, 6)]
print(f"Quadrados (list comprehension): {quadrados_compr}")

# Com condição: apenas números pares
pares = [n for n in range(1, 11) if n % 2 == 0]
print(f"Apenas pares de 1 a 10       : {pares}")

# =============================================================================
# RESUMO
# =============================================================================
print("\n" + "=" * 45)
print("          RESUMO FINAL")
print("=" * 45)
print("""
  CRIAÇÃO
    lista = []              → lista vazia
    lista = [1, 2, 3]       → lista com itens

  ACESSO
    lista[0]                → primeiro item (índice começa em 0)
    lista[-1]               → último item
    lista[1:4]              → fatia do índice 1 ao 3

  MÉTODOS PRINCIPAIS
    .append(item)           → adiciona ao final
    .insert(i, item)        → insere na posição i
    .extend(outra_lista)    → junta outra lista ao final
    .remove(item)           → remove primeira ocorrência
    .pop(i)                 → remove e retorna item no índice i
    .sort()                 → ordena a lista
    .reverse()              → inverte a ordem
    .index(item)            → retorna índice do item
    .count(item)            → conta ocorrências do item
    .copy()                 → retorna uma cópia independente
    .clear()                → remove todos os itens

  FUNÇÕES ÚTEIS
    len(lista)              → número de itens
    sum(lista)              → soma dos itens
    max(lista)              → maior valor
    min(lista)              → menor valor
    sorted(lista)           → nova lista ordenada (sem alterar a original)

  VERIFICAÇÃO
    item in lista           → True se item existir na lista
    item not in lista       → True se item NÃO existir

  LIST COMPREHENSION
    [expr for x in lista]           → cria lista com expressão
    [expr for x in lista if cond]   → com filtro
""")
