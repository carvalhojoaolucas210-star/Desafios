import os

def calcular_clt(salario_bruto):
    # Desconto fixo de 8% para INSS
    inss = salario_bruto * 0.08
    # Desconto de 10% para IRRF apenas se bruto > 2000
    irrf = salario_bruto * 0.10 if salario_bruto > 2000 else 0
    liquido = salario_bruto - inss - irrf
    return liquido, inss, irrf

def calcular_freelancer(horas, valor_hora):
    # Recebe por hora trabalhada
    bruto = horas * valor_hora
    # Desconto fixo de 5%
    desconto = bruto * 0.05
    return bruto - desconto, desconto

def salvar_em_arquivo(conteudo_relatorio):
    try:
        caminho = "relatorio_folha.txt"
        with open(caminho, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo_relatorio)
        print(f"Relatório salvo com sucesso em: {os.path.abspath(caminho)}")
    except Exception as e:
        print(f"Erro ao salvar o arquivo: {e}")

def main():
    funcionarios = []
    
    while True:
        print("\n--- SISTEMA DE FOLHA DE PAGAMENTO ---")
        print("1. Cadastrar funcionário")
        print("2. Gerar relatório no console")
        print("3. Salvar relatório em arquivo")
        print("4. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            try:
                nome = input("Nome: ").strip()
                if not nome:
                    print("Erro: O nome não pode ser vazio.")
                    continue
                
                tipo = input("Tipo (estagiario, clt, freelancer): ").lower().strip()
                
                if tipo == "clt":
                    bruto = float(input("Salário Bruto: "))
                    if bruto <= 0:
                        print("Erro: Salário deve ser maior que zero.")
                        continue
                    liq, inss, irrf = calcular_clt(bruto)
                    dados = {"nome": nome, "tipo": "CLT", "bruto": bruto, "inss": inss, "irrf": irrf, "liq": liq}
                
                elif tipo == "estagiario":
                    bruto = float(input("Salário Fixo: "))
                    if bruto <= 0:
                        print("Erro: Salário deve ser maior que zero.")
                        continue
                    dados = {"nome": nome, "tipo": "Estagiário", "bruto": bruto, "inss": 0, "irrf": 0, "liq": bruto}
                
                elif tipo == "freelancer":
                    h = float(input("Horas trabalhadas: "))
                    v = float(input("Valor por hora: "))
                    if h <= 0 or v <= 0:
                        print("Erro: Valores devem ser maiores que zero.")
                        continue
                    liq, desc = calcular_freelancer(h, v)
                    dados = {"nome": nome, "tipo": "Freelancer", "bruto": h*v, "inss": desc, "irrf": 0, "liq": liq}
                else:
                    print("Tipo de funcionário inválido.")
                    continue

                funcionarios.append(dados)
                print("Funcionário cadastrado com sucesso!")

            except ValueError:
                print("Erro: Por favor, insira apenas números para valores salariais.")

        elif opcao == "2" or opcao == "3":
            if not funcionarios:
                print("Nenhum funcionário cadastrado no sistema.")
                continue
            
            # Montando o relatório
            relatorio = "=== Relatório de Folha de Pagamento ===\n"
            total_pago = 0
            for f in funcionarios:
                relatorio += f"Nome: {f['nome']}\n"
                relatorio += f"Tipo: {f['tipo']}\n"
                relatorio += f"Salário Bruto: R$ {f['bruto']:.2f}\n"
                relatorio += f"Desconto INSS: R$ {f['inss']:.2f}\n"
                relatorio += f"Desconto IRRF: R$ {f['irrf']:.2f}\n"
                relatorio += f"Salário Líquido: R$ {f['liq']:.2f}\n"
                relatorio += "-" * 30 + "\n"
                total_pago += f['liq']
            relatorio += f"Total pago pela empresa: R$ {total_pago:.2f}"

            if opcao == "2":
                print(relatorio)
            else:
                salvar_em_arquivo(relatorio)

        elif opcao == "4":
            print("Encerrando o sistema!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()