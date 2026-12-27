# FUNÇÕES (def)

# --- Função sem variavel ---
def funcao_sem_variavel():
    print("Olá não tenho variavel")
funcao_sem_variavel()   # chamada

# --- Função com UMA variavel ---
def saudacao(name):
    print(f"olá, {name}")
saudacao("ELEVEN") 

# --- Função com MUITAS variaveis ---
def somar(a, b):
    print(a+b)
somar(1,2)

# --- Função com MUITAS variaveis e return ---
def somar(a, b):
    return a+b
a = somar(1,2)
print(a)

# NOMENCLATURA DAS VARIÁVEIS

def subtracao(a,b):
    return a-b 
resultado_subtracao = subtracao(4, 2)
print(resultado_subtracao)

# TRATAMENTO DE ERRO (try / except)
try:
    resultado_subtracao = subtracao("5", 3)
    print(resultado_subtracao)
except:
    print("Deu errado")

# EXEMPLO 1
try:
    lista = [1, 2, 3]
    print(lista[10])
except IndexError:
    print("Erro indice fora da lista!")

# DICIONÁRIO
pessoa =  {
    "nome": "ELEVEN",
    "idade": 23,
    "altura": 1.62,
    "maePet": True,
    "gatos": ["Renata", "Renato"]
}

print(pessoa["nome"])
print(pessoa["gatos"][0])

# --- get(PROCURAR CHAVE OU ERRO) ---
print(pessoa.get("email", "não cadastrado"))
pessoa["altura"] = 1.90
print(pessoa)

# --- deletar a chave ---
del pessoa["nome"]
print(pessoa)

# --- percorre cada valor da chave ---
for chave in pessoa:
    print(chave, pessoa[chave])

print(pessoa.keys)      # Lista todas as chaves da lista
print(pessoa.values)    #valores da chave
print(pessoa.items)     #valores + chave

# --- DICIONARIO ALINANHADO ---

alunoX = {
    "nome": "Fernanda",
    "notas": {
        "matematica": 9,
        "portugues": 8,
        "ciencias": 10
    }
}

print(alunoX["notas"]["matematica"])


# --- FUNÇÕES GIT ---
"""
CONFIGURAR
git config --global user.name "Seu Nome"
git config --global user.email "seuemail@exemplo.com

INICIAR
git add --A         #todos os arquivos
git add --aula1.py  #apenas um especifico

COMMIT
git commit -m "Primeiro commit: cria arquivo inicial"

PUBLICAR
git push -u origin main
"""
