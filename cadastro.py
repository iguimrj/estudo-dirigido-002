# Cadastro Simples
from funcoes import pode_entrar

nome = input("Nome: ")
idade = int(input("Idade: "))

status = pode_entrar(idade)
print(f"{nome}, {status}")