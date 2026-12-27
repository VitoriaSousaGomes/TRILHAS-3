# 4 PILLARES PROGRAMAÇÃO OBJETO
"""
1 - Abstração (focar no essencial e esconder o que não importa para o contexto)
2 - Encapsulamento (proteger os dados internos do objeto permitindo acesso por meio de métodos controlados)
3 - Herança (classe filha que herda atributos e métodos da classe mãe, adicion ou modificar comportamentos)
4 - Polimorfismo (a capacidade de objetos diferentes responsabilizam mensagem de formas diferentes)
"""

# --- Montar uma classe (primeira letra tem que ser MAIUSCULA) ---
class Cachorro:
    pass

# --- Instanciar ---
hulk = Cachorro()
gigante = Cachorro()

#Exemplo
class Pessoa:
    def __init__(self, nome:str, idade:int):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Olá meu nome é {self.nome} e tenho {self.idade} anos.")

pessoa1 = Pessoa("Vitória", 23)
pessoa2 = Pessoa("Renata", 10)
pessoa3 = Pessoa("Renato Jr", 5)

pessoa3.apresentar()


# EXEMPLO DE ABSTRAÇÃO
class Cafeteria:
    def __init__(self):
        pass

    def aquecer_agua(self):
        print("Água está sendo aquecida")

    def passar_agua(self):
        print("Passando água no pó de café")

    def fazer_cafe(self):
        self.aquecer_agua()
        self.passar_agua()
        print("Café pronto")

minha_cafeteria = Cafeteria()
minha_cafeteria.fazer_cafe()

# ENCAPSULAMENTO
class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, valor):
        if valor <=0:
            print("Deposito inválido")
            return
        self.saldo += valor
        print(f"Deposito de R$ {valor:.2f}. OK")
    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente")
            return
        self.saldo -= valor
        print(f"Saque de R$ {valor:.2f}. OK")
    def ver_saldo(self):
        return self.saldo

conta = ContaBancaria("Eleven, 100")
conta.depositar(50)
conta.sacar(30)
print(f"seu saldo atual é de: R$ {conta.ver_saldo()}")

# HERANÇA
class Animal:
    def __init__(self, nome):
        self.nome = nome

    def comer(self):
        print(f"{self.nome} está comendo")
    def dormir(self):
            print(f"{self.nome} está dormindo")

class Cachorro(Animal):
    def latir(self):
        print(f"{self.nome} está latindo")

class Avestruz(Animal):
    def seduz(self):
        print(f"{self.nome} está seduzindo")

peteleco = Cachorro("peteleco")
avestruz = Avestruz("Avestruz que te seduz") 

peteleco.latir()
avestruz.seduz()

# POLIMORFISMO

class Animal:
    def __init__(self, nome):
        self.nome = nome

    def seduzindo(self):
        print("...")
class Cachorro(Animal):
    def seduzindo(self):
            print(f"{self.nome} está te seduzindo au au")
class Avestruz(Animal):
    def seduzindo(self):
            print(f"{self.nome} está te seduzindo tam-tam")

peteleco = Cachorro("peteleco")
avestruz = Avestruz("Avestruz que te seduz") 

animais = [Cachorro("peteleco"), Avestruz("Avestruz que te seduz")]

for animal in animais:
    animal.seduzindo()
