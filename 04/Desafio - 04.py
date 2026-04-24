import os

lista_estoque = []
lista_vendas = []


class Produto:
    def __init__(self, nome, preco, est_inicial):
        self.nome = nome
        self.preco = preco
        self.est_inicial = est_inicial


def limpa_tela():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


def menu():
    print("\n_______________MENU_________________")
    print("1 - Cadastrar produto")
    print("2 - Selecionar produto")
    print("3 - Gerar relatório")
    print("4 - Sair")
    print("____________________________________")


def cadastrar_produto(lista_estoque):
    limpa_tela()
    
    print("_____Novo cadastro______")
    nome = input("Qual seria o nome do produto? ")
    
    if not nome.strip():
        print("[Sistema] O nome do produto não pode ficar vazio.")
        return

    try:
        preco = float(input("Preço(R$): "))
        est_inicial = int(input("Estoque inicial: ")) # Ajustado para int
        
        # Validação extra pedida no roteiro
        if preco <= 0 or est_inicial < 0:
            print("[Sistema] O preço deve ser maior que zero e o estoque não pode ser negativo.")
            return

        novo_produto = Produto(nome, preco, est_inicial)
        lista_estoque.append(novo_produto)
        print("\nProduto cadastrado com sucesso!")
        
    except ValueError:
        print("[Sistema] Digite valores numéricos válidos.")


def gerar_relatorio(lista_vendas):
    limpa_tela()
    if not lista_vendas:
        print("Nenhuma venda registrada até o momento")
        print("_______________________________________")
        return
    
    total_arrecadado = 0
    
    for venda in lista_vendas:
        print(f"Cliente: {venda['cliente']}")
        print(f"Produto: {venda['produto']}")
        print(f"Quantidade: {venda['quantidade']}")
        print(f"Valor Bruto: R$ {venda['valor_bruto']:.2f}")
        print(f"Desconto: R$ {venda['desconto']:.2f}")
        print(f"Valor Final: R$ {venda['valor_final']:.2f}")
        print("-" * 40)

        total_arrecadado += venda['valor_final']

    print(f"----- VALOR TOTAL ARRECADADO PELA LOJA: R$ {total_arrecadado:.2f} -----")
    print("-" * 40)


def selecionar_produto(lista_estoque):
    limpa_tela()
    produto_encontrado = None
    valor_venda = 0
    valor_final = 0
    desconto = 0
    
    print("________Selecionar Produto_________\n")
    nome_cliente = input("Qual o nome do cliente? ")
    
    if not nome_cliente.strip():
        print("[Sistema] O nome do cliente não pode ficar vazio.")
        return

    # Listando os produtos ANTES da compra (Vitrine)
    print("\n--- Produtos Disponíveis ---")
    if not lista_estoque:
        print("Nenhum produto cadastrado no momento.")
        return
    for p in lista_estoque:
        print(f"- {p.nome} | R$ {p.preco:.2f} | Estoque: {p.est_inicial}")
    print("----------------------------\n")

    nome_busca = input("Qual produto deseja comprar? ")
      
    for p in lista_estoque:
        if p.nome.lower() == nome_busca.lower():
            produto_encontrado = p
            break

    if produto_encontrado:
        try:
            qtd = int(input(f"Quanto(s) {produto_encontrado.nome} deseja? "))
            
            if qtd <= 0:
                print("A quantidade deve ser maior que zero.")
                return

            if qtd <= produto_encontrado.est_inicial:
                valor_venda = qtd * produto_encontrado.preco
                
                if qtd > 10:
                    desconto = (5/100) * valor_venda
                    valor_final = valor_venda - desconto
                    
                    # Correção: Baixa no estoque também acontece aqui
                    produto_encontrado.est_inicial -= qtd 
                    
                    print(f"O valor total bruto será de: R$ {valor_venda:.2f}")
                    print("__________________________________________")
                    print(f"Desconto aplicado: R$ {desconto:.2f}")
                    print(f"O valor final com desconto será de: R$ {valor_final:.2f}")
                    
                    # Recibo com todos os detalhes
                    recibo = {
                             "cliente": nome_cliente,
                             "produto": produto_encontrado.nome,
                             "quantidade": qtd,
                             "valor_bruto": valor_venda,
                             "desconto": desconto,
                             "valor_final": valor_final
                            }
                    lista_vendas.append(recibo)
                else:
                    produto_encontrado.est_inicial -= qtd
                    print(f"O valor total da venda será de: R$ {valor_venda:.2f}")
                    
                    recibo = {
                             "cliente": nome_cliente,
                             "produto": produto_encontrado.nome,
                             "quantidade": qtd,
                             "valor_bruto": valor_venda,
                             "desconto": 0,
                             "valor_final": valor_venda
                            }
                    lista_vendas.append(recibo)
            else:
                print("Estoque insuficiente!")
        
        except ValueError:
            print("Digite um numero inteiro válido.")
    else:
        print("Produto não localizado no sistema.")


def main():
    opcao_menu = 0 
    
    while opcao_menu != 4:
        menu()
        try:
            opcao_menu = int(input("Digite a opção que desejar: "))
            
            if opcao_menu == 1:
                cadastrar_produto(lista_estoque)
            elif opcao_menu == 2:
                selecionar_produto(lista_estoque)
            elif opcao_menu == 3:
                gerar_relatorio(lista_vendas)
            elif opcao_menu == 4:
                print("Saindo do programa...")             
            else:
                print("Opção inválida!")
        except ValueError:
            print("Por favor, digite apenas números.")

if __name__ == "__main__":
    main()