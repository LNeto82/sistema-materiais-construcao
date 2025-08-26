# Lista global para armazenar os materiais. Usamos uma lista de dicionários.
materiais = []

def cadastrar_material():
    """Permite o cadastro de um novo material no sistema."""
    print("\n--- Cadastro de Material ---")
    nome = input("Digite o nome do material: ")
    fabricante = input("Digite o nome do fabricante: ")
    
    # Validação de tipo de dado para preço
    while True:
        try:
            preco_str = input("Digite o preço unitário (ex: 250.75): ")
            preco = float(preco_str.replace(',', '.'))
            if not isinstance(preco, float):
                raise ValueError
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite um preço numérico.")
            
    # Validação de tipo de dado para quantidade
    while True:
        try:
            quantidade_str = input("Digite a quantidade em estoque: ")
            quantidade = int(quantidade_str)
            if not isinstance(quantidade, int):
                raise ValueError
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite uma quantidade inteira.")

    material = {
        'nome': nome,
        'fabricante': fabricante,
        'preco': preco,
        'quantidade': quantidade
    }
    materiais.append(material)
    print(f"Material '{nome}' cadastrado com sucesso!")

def listar_materiais():
    """Exibe a lista de todos os materiais cadastrados."""
    if not materiais:
        print("\nNenhum material cadastrado.")
        return
        
    print("\n--- Materiais Disponíveis ---")
    for i, material in enumerate(materiais):
        print(f"[{i}] Nome: {material['nome']}")
        print(f"    Fabricante: {material['fabricante']}")
        # Formatação do preço para duas casas decimais
        print(f"    Preço Unitário: R$ {material['preco']:.2f}")
        print(f"    Estoque: {material['quantidade']} unidades")
        print("-" * 20)

def realizar_venda():
    """Realiza a venda de um material, atualizando o estoque e aplicando desconto."""
    if not materiais:
        print("\nNão é possível realizar vendas. Nenhum material cadastrado.")
        return
        
    listar_materiais()
    
    try:
        indice = int(input("\nDigite o número do material que deseja vender: "))
        if 0 <= indice < len(materiais):
            material_selecionado = materiais[indice]
            
            quantidade_desejada = int(input(f"Quantas unidades de '{material_selecionado['nome']}' você deseja comprar? "))
            
            # Validação obrigatória: impede a venda se a quantidade for maior que o estoque
            if quantidade_desejada > material_selecionado['quantidade']:
                print(f"Erro: Quantidade solicitada ({quantidade_desejada}) excede o estoque ({material_selecionado['quantidade']}).")
                return
            
            valor_bruto = quantidade_desejada * material_selecionado['preco']
            desconto = 0
            
            # Validação obrigatória: aplica desconto se o valor for maior que R$ 500
            if valor_bruto > 500:
                desconto = valor_bruto * 0.05 # Exemplo: 5% de desconto
                print(f"Parabéns! Você ganhou um desconto de 5% ({desconto:.2f})!")
            
            valor_final = valor_bruto - desconto
            
            # Atualização de estoque usando operador de atribuição -=
            material_selecionado['quantidade'] -= quantidade_desejada
            
            # Exibição do relatório de compra
            print("\n--- Resumo da Compra ---")
            print(f"Material: {material_selecionado['nome']}")
            print(f"Quantidade: {quantidade_desejada}")
            print(f"Valor Bruto: R$ {valor_bruto:.2f}")
            print(f"Desconto Aplicado: R$ {desconto:.2f}")
            print(f"Valor Final: R$ {valor_final:.2f}")
            
            print("\n--- Estado Atualizado do Estoque ---")
            print(f"O estoque de '{material_selecionado['nome']}' agora é de {material_selecionado['quantidade']} unidades.")
            
        else:
            print("Índice de material inválido.")
            
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")

def menu():
    """Função principal que exibe o menu e controla o fluxo do programa."""
    while True:
        print("\n### Sistema de Gerenciamento de Material de Construção ###")
        print("1. Cadastrar novo material")
        print("2. Listar materiais")
        print("3. Realizar venda")
        print("4. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            cadastrar_material()
        elif opcao == '2':
            listar_materiais()
        elif opcao == '3':
            realizar_venda()
        elif opcao == '4':
            print("Saindo do sistema. Até mais!")
            break
        else:
            print("Opção inválida. Por favor, escolha novamente.")

# Execução do programa
if __name__ == "__main__":
    menu()