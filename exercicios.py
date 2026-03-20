# =========================
# EXERCÍCIOS - MÓDULOS
# =========================
import math
import calendar

# Operações matemáticas
calc1 = math.cos(math.pi / 2) + math.sin(math.pi / 2)
print("Resultado 1:", calc1)

calc2 = math.sqrt(3)
print("Raiz de 3:", calc2)

calc3 = math.log2(10)
print("Log2 de 10:", calc3)

# Calendário
print("2018 é bissexto?", calendar.isleap(2018))

dias = list(calendar.day_abbr)

print("22/05/1992 foi:", dias[calendar.weekday(1992, 5, 22)])
print("Julho de 2000 começou em:", dias[calendar.weekday(2000, 7, 1)])


# =========================
# EXERCÍCIOS - VARIÁVEIS
# =========================
num1 = 1
num2 = 2.3
soma = num1 + num2

print(isinstance(num1, int))
print(isinstance(num2, float))
print(isinstance(soma, float))

# Divisões
print(1 / 4)
print(1.0 / 4)

# IMC simples
peso = 65.8
altura = 1.76
imc_valor = peso / (altura ** 2)
print("IMC:", imc_valor)


# =========================
# EXERCÍCIOS - OPERADORES
# =========================
valor = 7

print(valor * 2 > 10)
print(valor / 3 < 5)
print(valor ** 2 == 49)

y_valor = 3

print(y_valor < 10 and valor > 10)
print(y_valor >= 3 or valor == 8)
print(y_valor != 4)

# IMC novamente
print("IMC novamente:", peso / (altura ** 2))


# =========================
# EXERCÍCIOS - STRINGS
# =========================
texto = "Curso de graduação Universidade Univille Campus - Joinville!"

partes = texto.split()
print(partes[4], partes[7])

# String invertida
print(texto[::-1])


# =========================
# EXERCÍCIOS - LISTAS
# =========================
dados_pib = [
    ["china", 23120],
    ["usa", 19360],
    ["india", 9447],
    ["japan", 5405],
    ["germany", 4150],
    ["russia", 4000],
    ["indonesia", 3243],
    ["brazil", 3219]
]

# Adicionando novo país
novo_pais = ["Turquia", 94635]
dados_pib.append(novo_pais)

print(dados_pib)


# =========================
# EXERCÍCIOS - DICIONÁRIOS
# =========================
pib_dict = {
    "china": 23120,
    "usa": 19360,
    "india": 9447,
    "japan": 5405,
    "germany": 4150,
    "russia": 4000,
    "indonesia": 3243,
    "brazil": 3219
}

# Adicionando novo item
pib_dict["ethiopia"] = 195

# Lista de países
print(list(pib_dict.keys()))

# Soma dos valores
total_pib = sum(pib_dict.values())
print("Total:", total_pib)

# Adicionando total ao dicionário
pib_dict["total"] = total_pib
print(pib_dict)


# =========================
# EXERCÍCIOS - CONTROLE DE FLUXO (IMC)
# =========================
altura_cf = 3.5
peso_cf = 300.4

indice_massa = peso_cf / (altura_cf ** 2)

if indice_massa < 16:
    classificacao = "Magreza grave"
elif indice_massa < 17:
    classificacao = "Magreza moderada"
elif indice_massa < 18.5:
    classificacao = "Magreza leve"
elif indice_massa < 25:
    classificacao = "Saudável"
elif indice_massa < 30:
    classificacao = "Sobrepeso"
elif indice_massa < 35:
    classificacao = "Obesidade Grau I"
elif indice_massa < 40:
    classificacao = "Obesidade Grau II (severa)"
else:
    classificacao = "Obesidade Grau III (mórbida)"

print("Classificação IMC:", classificacao)