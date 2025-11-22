# Calculadora de Pedidos

def verifica_pagamento(forma, valor):
    if forma == "cartao" and valor > 20:
        return "Aceito!"
    elif forma == "pix":
        return "Aceito!"
    elif forma == "dinheiro" and valor == 10:
        return "Aceito!"
    else:
        return "Não aceito."

# Loop para 3 pedidos
for pedido in range(3):
    print(f"\n--- Pedido {pedido + 1} ---")
    forma = input("Forma de pagamento: ").lower()
    valor = float(input("Valor: "))
    
    resultado = verifica_pagamento(forma, valor)
    print(resultado)