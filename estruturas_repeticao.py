# =============================================================================
# ESTRUTURAS DE REPETIÇÃO EM PYTHON
# OBJETIVO: Aprender como repetir blocos de código usando loops.
# =============================================================================

# O que são estruturas de repetição?
# São comandos que permitem executar um bloco de código várias vezes,
# sem precisar escrever o mesmo código repetidamente.
# Em Python temos dois tipos principais: 'for' e 'while'.

# =============================================================================
# 1. LOOP FOR
# =============================================================================
# O 'for' percorre (itera) sobre uma sequência de itens,
# executando o bloco de código uma vez para cada item.

print("=" * 40)
print("EXEMPLOS COM FOR")
print("=" * 40)

# Exemplo 1: Percorrendo uma lista
frutas = ["maçã", "banana", "laranja", "uva"]
print("\n-- Frutas da lista --")
for fruta in frutas:
    # 'fruta' é uma variável temporária que recebe cada item da lista a cada volta
    print(f"Fruta: {fruta}")

# Exemplo 2: Usando range()
# range(n) gera uma sequência de números de 0 até n-1
print("\n-- Contando de 0 a 4 com range(5) --")
for numero in range(5):
    print(f"Número: {numero}")

# Exemplo 3: range com início e fim
# range(inicio, fim) gera números de 'inicio' até 'fim - 1'
print("\n-- Contando de 1 a 5 com range(1, 6) --")
for numero in range(1, 6):
    print(f"Número: {numero}")

# Exemplo 4: range com passo (step)
# range(inicio, fim, passo) pula de 'passo' em 'passo'
print("\n-- Números pares de 0 a 10 com range(0, 11, 2) --")
for numero in range(0, 11, 2):
    print(f"Par: {numero}")

# Exemplo 5: enumerate() — obtém índice e valor ao mesmo tempo
print("\n-- Lista com índice usando enumerate() --")
nomes = ["Ana", "Bruno", "Carlos"]
for indice, nome in enumerate(nomes, start=1):
    print(f"{indice}. {nome}")

# =============================================================================
# 2. LOOP WHILE
# =============================================================================
# O 'while' repete o bloco de código ENQUANTO uma condição for verdadeira.
# Cuidado: se a condição nunca se tornar falsa, o loop roda para sempre!

print("\n" + "=" * 40)
print("EXEMPLOS COM WHILE")
print("=" * 40)

# Exemplo 1: Contagem simples
print("\n-- Contando de 1 a 5 com while --")
contador = 1
while contador <= 5:
    print(f"Contador: {contador}")
    contador += 1  # Equivale a: contador = contador + 1
    # IMPORTANTE: sempre atualize a variável da condição para evitar loop infinito!

# Exemplo 2: Loop com entrada do usuário
print("\n-- Adivinhe o número secreto --")
numero_secreto = 7
tentativa = 0

while tentativa != numero_secreto:
    try:
        tentativa = int(input("Digite um número entre 1 e 10: "))
        if tentativa != numero_secreto:
            print("Errou! Tente novamente.")
    except ValueError:
        print("Por favor, digite apenas números inteiros.")

print(f"Parabéns! Você acertou! O número era {numero_secreto}.")

# =============================================================================
# 3. COMANDOS ESPECIAIS DENTRO DE LOOPS: break e continue
# =============================================================================

print("\n" + "=" * 40)
print("BREAK E CONTINUE")
print("=" * 40)

# break: INTERROMPE o loop imediatamente
print("\n-- Usando break: para quando encontrar o número 3 --")
for numero in range(1, 10):
    if numero == 3:
        print("Encontrei o 3! Parando o loop.")
        break
    print(f"Número: {numero}")

# continue: PULA para a próxima repetição, ignorando o restante do bloco
print("\n-- Usando continue: pula o número 3 --")
for numero in range(1, 6):
    if numero == 3:
        print("Pulando o 3...")
        continue
    print(f"Número: {numero}")

# =============================================================================
# 4. LOOP FOR COM ELSE E WHILE COM ELSE
# =============================================================================
# Em Python, loops podem ter um bloco 'else' que roda quando o loop
# termina normalmente (sem ser interrompido por 'break').

print("\n" + "=" * 40)
print("FOR / WHILE COM ELSE")
print("=" * 40)

# Exemplo com for + else
print("\n-- Procurando 'manga' na lista de frutas --")
frutas = ["maçã", "banana", "laranja"]
for fruta in frutas:
    if fruta == "manga":
        print("Manga encontrada!")
        break
else:
    # Este bloco roda porque o loop terminou sem encontrar 'manga' (sem break)
    print("Manga não está na lista.")

# =============================================================================
# 5. LOOPS ANINHADOS (NESTED LOOPS)
# =============================================================================
# É possível colocar um loop dentro de outro.
# O loop interno completa todas as suas repetições a cada volta do loop externo.

print("\n" + "=" * 40)
print("LOOPS ANINHADOS")
print("=" * 40)

print("\n-- Tabuada do 1 ao 3 --")
for numero in range(1, 4):
    for multiplicador in range(1, 6):
        resultado = numero * multiplicador
        print(f"{numero} x {multiplicador} = {resultado}")
    print()  # Linha em branco entre as tabuadas

# =============================================================================
# RESUMO
# =============================================================================
print("=" * 40)
print("         RESUMO FINAL")
print("=" * 40)
print("""
  for item in sequencia  → percorre cada item de uma sequência
  range(n)               → gera números de 0 até n-1
  range(i, f)            → gera números de i até f-1
  range(i, f, passo)     → gera números pulando de 'passo' em 'passo'
  enumerate(lista)       → retorna índice + valor de cada item
  while condição         → repete enquanto a condição for True
  break                  → interrompe o loop imediatamente
  continue               → pula para a próxima repetição
  else (em loops)        → executa se o loop terminou sem break
""")
