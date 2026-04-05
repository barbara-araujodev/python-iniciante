# =============================================================================
# PROJETO: GERENCIADOR DE TAREFAS (TASK MANAGER)
# OBJETIVO: Ensinar os fundamentos de Python para iniciantes.
# =============================================================================

# 1. VARIÁVEIS E TIPOS DE DADOS
# Variáveis são como "caixas" que guardam informações.
# Aqui criamos uma lista (list) para armazenar nossas tarefas.
tarefas = []

# 2. FUNÇÕES (def)
# Funções são blocos de código que realizam uma tarefa específica.
# Elas ajudam a organizar o código e evitar repetição.

def adicionar_tarefa():
    """Função para adicionar uma nova tarefa à lista."""
    # 'input()' recebe o que o usuário digita no teclado (sempre como texto/string)
    nova_tarefa = input("Digite a descrição da tarefa: ")
    
    # '.append()' é um método de listas que adiciona um item ao final dela.
    tarefas.append(nova_tarefa)
    print(f"Tarefa '{nova_tarefa}' adicionada com sucesso!")

def mostrar_tarefas():
    """Função para exibir todas as tarefas cadastradas."""
    # 'if' (se) verifica uma condição. 
    # Em Python, uma lista vazia é considerada "False".
    if not tarefas:
        print("\nA lista de tarefas está vazia.")
    else:
        print("\n--- SUAS TAREFAS ---")
        # 'enumerate' nos dá o índice (posição) e o valor do item na lista.
        # 'for' é um loop que percorre cada item da lista.
        for indice, tarefa in enumerate(tarefas, start=1):
            print(f"{indice}. {tarefa}")
        print("--------------------\n")

def remover_tarefa():
    """Função para remover uma tarefa pelo seu número."""
    mostrar_tarefas()
    if tarefas:
        # 'try/except' serve para tratar erros. 
        # Se o usuário digitar algo que não seja número, o programa não "quebra".
        try:
            numero = int(input("Digite o número da tarefa que deseja remover: "))
            # Listas em Python começam no índice 0, por isso subtraímos 1.
            tarefa_removida = tarefas.pop(numero - 1)
            print(f"Tarefa '{tarefa_removida}' removida!")
        except (ValueError, IndexError):
            # ValueError: se não for número. IndexError: se o número não existir na lista.
            print("Erro: Número inválido! Tente novamente.")

# 3. O LOOP PRINCIPAL (while)
# O 'while True' cria um loop infinito que só para quando usamos o comando 'break'.
# Isso mantém o menu rodando até o usuário decidir sair.

def menu_principal():
    while True:
        print("\n=== MENU DO GERENCIADOR ===")
        print("1. Adicionar Tarefa")
        print("2. Mostrar Tarefas")
        print("3. Remover Tarefa")
        print("4. Sair")
        
        opcao = input("Escolha uma opção (1-4): ")

        # 4. CONDICIONAIS (if, elif, else)
        # Controlam o fluxo do programa baseado na escolha do usuário.
        if opcao == '1':
            adicionar_tarefa()
        elif opcao == '2':
            mostrar_tarefas()
        elif opcao == '3':
            remover_tarefa()
        elif opcao == '4':
            print("Saindo do programa... Até logo!")
            break  # Interrompe o loop 'while' e encerra o programa.
        else:
            print("Opção inválida! Escolha um número entre 1 e 4.")

# 5. PONTO DE ENTRADA
# Esta verificação garante que o menu só rode se o arquivo for executado diretamente.
if __name__ == "__main__":
    print("Bem-vindo ao seu primeiro projeto Python!")
    menu_principal()

# --- RESUMO DOS CONCEITOS APRENDIDOS ---
# - Variáveis: Armazenam dados (ex: tarefas = [])
# - Listas: Coleções de itens (ex: .append(), .pop())
# - Funções: Blocos de código reutilizáveis (def)
# - Input/Output: Interação com o usuário (input(), print())
# - Loops: Repetição de código (for, while)
# - Condicionais: Tomada de decisão (if, elif, else)
# - Tratamento de Erros: try/except
