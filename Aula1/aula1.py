"""
AULA 1 - Fundamentos do Python
- Variaveis e tipos de dados
- Entrada de dados (input)
- Operadores aritméticos
"""

# ===================================================
# 1. VARIÁVEIS E TIPOS DE DADO
# ===================================================

nome = 'Vitória'          #String (texto)
idade = 24                #int (inteiro)
altura = 1.80             #float (decimal)
professora = True         #boleana (verdadeiro-falso)

print(f"Olá, meu nome é {nome}, tenho {idade} de idade, {altura} de altura")

"""
- print() - para mostrar o valor
- uso do f format, para colocar textos, e aceitar as aspas
- a variavel tem dentro de {}
"""

# ===================================================
# 2. ENTRADA DE DADOS (input)
# ===================================================

"""
- para String = input("Digite seu nome:") ou str(input("Digite seu nome:"))
- para valor numerico int(input("Digite seu nome:"))
- para flutuante float(input("Digite seu nome:"))
"""

entrada_de_dados = input("Digite seu nome: ")
print(f"Seu nome é: {entrada_de_dados}")

# ===================================================
# 3. OPERADORES ARITMÉTICOS
# ===================================================

"""
formatação(quantidade de casas) - divisao = a / b | {divisao:.2f}
Precedência - Parênteses, Expoentes, Multiplicação e Divisão, e por fim Adição e Subtração.
"""
a, b, c, d = 5, 7, 3, 4

divisao = a / b
divisao_int = a // b
multiplicacao = a * b
Subtracao = a - b
soma = a + b 
resto = a % b
potencia = a ** b

print(f"Soma: {a + b}")
print(f"Subtração: {a - b}")
print(f"Multiplicação: {a * b}")
print(f"Divisão: {a / b}")
print(f"Divisão: {divisao:.2f}")
print(f"Divisão inteira: {a // b}")
print(f"Resto: {a % b}")
print(f"Potência: {a ** b}")


# Ordem de operações com parênteses
conta = a + b * d
conta = (a + b)* d

print(f"O resultado da conta é {conta}")