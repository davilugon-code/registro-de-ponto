from datetime import datetime

class Funcionario:
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula
        self.registros_ponto = []

    def __str__(self):
        return f"Nome: {self.nome}, Matrícula: {self.matricula}"

    def registrar_entrada(self):
        entrada = datetime.now()
        self.registros_ponto.append({'entrada': entrada, 'saída': None})
        print(f"Entrada registrada para {self.nome} às {entrada}")

    def registrar_saida(self):
        saida = datetime.now()
        for registro in reversed(self.registros_ponto):
            if registro['saída'] is None:
                registro['saída'] = saida
                print(f"Saída registrada para {self.nome} às {saida}")
                return
        print("Nenhuma entrada encontrada para registrar saída.")
        
funcionarios = []

def registrar_funcionario(nome, matricula):
    funcionario = Funcionario(nome, matricula)
    funcionarios.append(funcionario)
    print(f"Funcionário {nome} registrado com sucesso.")
    
def listar_funcionarios():
    for funcionario in funcionarios:
        print(funcionario)
        
def calcular_horas_trabalhadas(funcionario):
    total_horas = 0
    for registro in funcionario.registros_ponto:
        if registro['saída']:
            horas_trabalhadas = (registro['saída'] - registro['entrada']).total_seconds() / 3600
            total_horas += horas_trabalhadas
    print(f"Horas trabalhadas por {funcionario.nome}: {total_horas:.2f} horas")

#menu
def menu():
    while True:
        print("\nMenu")
        print("1. Registrar Funcionário")
        print("2. Listar Funcionários")
        print("3. Registrar Entrada")
        print("4. Registrar Saída")
        print("5. Calcular Horas Trabalhadas")
        print("6. Sair")
        escolha = input("Escolha uma opção: ")
        if escolha == '1':
            nome = input("Nome do funcionário: ")
            matricula = input("Matrícula do funcionário: ")
            funcionario = Funcionario(nome, matricula)
            funcionarios.append(funcionario)
            print("Funcionário registrado com sucesso.")
        
        elif escolha == '2':
            listar_funcionarios()
        
        elif escolha == '3':
            matricula = input("Matrícula do funcionário: ")
            funcionario = next((f for f in funcionarios if f.matricula == matricula), None)
            if funcionario:
                funcionario.registrar_entrada()
            else:
                print("Funcionário não encontrado.")
        
        elif escolha == '4':
            matricula = input("Matrícula do funcionário: ")
            funcionario = next((f for f in funcionarios if f.matricula == matricula), None)
            if funcionario:
                funcionario.registrar_saida()
            else:
                print("Funcionário não encontrado.")
                
        elif escolha == '5':
            matricula = input("Matricula: ")
            funcionario = next((f for f in funcionarios if f.matricula == matricula), None)
            if funcionario:
                calcular_horas_trabalhadas(funcionario)
            else:
                print("Funcionário não encontrado.")
        
        else:
            print("Saindo do sistema.")
            break
        
menu()