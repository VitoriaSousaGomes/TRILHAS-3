"""
AULA 2 - Condicionais, Loops e Listas
- if / elif / else
- Operadores de comparação e lógicos
- Operadores aritméticos
"""

# ===================================================
# 1. COMPARADORES E OPERADORES LÓGICOS
# ===================================================

"""
Comparadores:
> maior q | >= maior igual
< menor q | <= menor igual
!= diferente de
== igual

Lógicos:
and (se uma for negativa)
or (pelo menos uma verdadeira)
not (fica ao contrário, se for true fica false)
"""

# ===================================================
# 2. CONDICIONAL IF / ELIF / ELSE
# ===================================================

#Simples
if False:
    print("Estou nesse IF")
else:
    print("Estou no ELSE")


if False:
    print("Estou nesse IF")
elif True:
    print("Estou no ELIF")
else:
    print("Estou no ELSE")


"""# Exemplo 1
print(f"EXEMPLO 1:")
if 5 > 4:
    print("Estou nesse IF")
elif '2' != '2':
    print("Estou no ELIF")
else:
    print("Estou no ELSE")

# Exemplo 2
print(f"EXEMPLO 2:")
if 5 > 5:
    print("Estou nesse IF")
elif '2' != 2:
    print("Estou no ELIF")
else:
    print("Estou no ELSE")

# Exemplo 3
print(f"EXEMPLO 3:")
if 5 >= 4 and 5 < 3:
    print("Estou nesse IF")
elif '2' != 2:
    print("Estou no ELIF")
else:
    print("Estou no ELSE")

# Exemplo 4
print(f"EXEMPLO 4:")
if (5 >= 4 and 5 < 6) or 5 == 4:
    print("Estou nesse IF")
elif '2' != 2:
    print("Estou no ELIF")
else:
    print("Estou no ELSE")"""


# ===================================================
# 3. LOOPS
# ===================================================

#Loops (while[quando n sabe, quando termina] e for[tem quantidade limitada pelo usuário])
x = 0

#while
while x < 4:
    print("Rodando")
    x+=1
print("Encerrou")

#Exemplo 1
"""for y in range(5):
    print("Rodando o for")
print("Encerrou")"""

"""#Exemplo 2
for y in "Eleven bb":
    print(y)
print("Encerrou")"""

"""#Exemplo 3
for y in [1,3,4,5,6]:
    print(y)
print("Encerrou")"""

# for com break
for y in range(6):
    if y == 5:
        break
    print(y)
print("Encerrou")

# ===================================================
# 4. LISTAS
# ===================================================

#Lista (ordenada)
x = [1,2,'3',4,5,6,'t', True]

# --- Acessar por índice ---
print(x[0])      # 1
print(x[1])      # 2
print(x[-1])     # True (ultimo)
print(x[-2])     # 't' (penultimo)

# -- Fatiamento (slicing) ---
print(x[1:4])   # [2, 2, '3']
print(x[:5])    # primeiros 5
print(x[2:])    # do indice 2 até o fim
print(x[::2])   # de 2 em 2


"""
- modificar um elemento dentro da lista(pega o indice) x[3] = ""
- adiciona no final na lista - .append()
- adiciona depois do indice indicado - .insert() [ex: x.insert(2,"RENATO JR")]
- remover um item .remove() [x.remove("RENATA")]
- remover o ultimo da lista - .pop()
- limpar tudo - .clear()
- quantas vezes se repete - .count() [ex: print(x.count(2))]
"""

# --- Modificar elementos ---
x[3] = "RENATA"
print(x)

# --- Adcionar ---
x.append("LUCIA")
x.insert(2,"RENATO JR")
print(x)

# --- Remover ---
x.remove("RENATA")
print(x)

x.pop()
# x.clear()

# --- Buscar ---
print(x)
print(x.count(2))


# ===================================================
# 5. FUNÇÕES ÚTEIS EM LISTAS
# ===================================================

y = [1,2,2,4,5,6]
print(len(y))     # tamanho
print(sum(y))     # soma
print(min(y))     # menor
print(max(y))     # maior

# --- Enumerate (indice + valor ) ---
for i, y in enumerate(y):
    print(i, y)


# ===================================================
# 5. JUNTAR LISTAS
# ===================================================
x = [1,2,2,4,5,6] 
y = [1,2,2,4,5,6]

a = x + y           # cria nova lista
print(F"x + y = {a}")

x.extend(y)         # modifica x (adiciona os itens de y no final)
print(f"x depois do extend: {x}")

