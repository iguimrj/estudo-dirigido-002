def sistema_caixa():
    """
    Sistema simples de caixa de loja
    Gerencia compras, verifica saldo e processa pagamentos
    """
    
    # Etapa 1: Pedir nome e saldo do cliente
    print("=== SISTEMA DE CAIXA ===")
    nome_cliente = input("Digite seu nome: ")
    
    while True:
        try:
            saldo = float(input("Digite seu saldo disponível: R$ "))
            if saldo < 0:
                print("Saldo não pode ser negativo!")
                continue
            break
        except ValueError:
            print("Por favor, digite um valor numérico válido!")
    
    print(f"\nBem-vindo(a), {nome_cliente}! Seu saldo: R$ {saldo:.2f}")
    
    # Etapa 2: Mostrar produtos
    print("\n--- PRODUTOS DISPONÍVEIS ---")
    produtos = {
        1: {"nome": "Camiseta", "preco": 29.90},
        2: {"nome": "Calça Jeans", "preco": 89.90},
        3: {"nome": "Tênis", "preco": 129.90}
    }
    
    for codigo, produto in produtos.items():
        print(f"{codigo} - {produto['nome']}: R$ {produto['preco']:.2f}")
    
    # Etapa 3: Escolher produto e quantidade
    while True:
        try:
            print("\n--- FAZER PEDIDO ---")
            codigo_produto = int(input("Digite o código do produto (1-3): "))
            
            if codigo_produto not in produtos:
                print("Código inválido! Escolha entre 1, 2 ou 3.")
                continue
            
            quantidade = int(input("Digite a quantidade: "))
            
            if quantidade <= 0:
                print("Quantidade deve ser maior que zero!")
                continue
                
            break
            
        except ValueError:
            print("Por favor, digite números válidos!")
    
    # Etapa 4: Calcular total
    produto_escolhido = produtos[codigo_produto]
    total = produto_escolhido["preco"] * quantidade
    
    print(f"\n--- RESUMO DO PEDIDO ---")
    print(f"Produto: {produto_escolhido['nome']}")
    print(f"Preço unitário: R$ {produto_escolhido['preco']:.2f}")
    print(f"Quantidade: {quantidade}")
    print(f"Total: R$ {total:.2f}")
    print(f"Saldo disponível: R$ {saldo:.2f}")
    
    # Etapa 5: Verificar se pode pagar
    if saldo >= total:
        # Etapa 6: Debitar do saldo
        saldo_final = saldo - total
        print(f"\n✅ COMPRA APROVADA!")
        print(f"Valor debitado: R$ {total:.2f}")
        
        # Etapa 7: Mostrar saldo final
        print(f"Saldo final: R$ {saldo_final:.2f}")
        return True, saldo_final
    else:
        falta = total - saldo
        print(f"\n❌ COMPRA RECUSADA!")
        print(f"Saldo insuficiente! Faltam: R$ {falta:.2f}")
        print(f"Seu saldo permanece: R$ {saldo:.2f}")
        return False, saldo

# Função adicional para múltiplas compras
def sistema_caixa_multiplo():
    """
    Sistema que permite múltiplas compras até o cliente decidir parar
    """
    print("=== SISTEMA DE CAIXA - MÚLTIPLAS COMPRAS ===")
    nome_cliente = input("Digite seu nome: ")
    
    while True:
        try:
            saldo = float(input("Digite seu saldo disponível: R$ "))
            if saldo < 0:
                print("Saldo não pode ser negativo!")
                continue
            break
        except ValueError:
            print("Por favor, digite um valor numérico válido!")
    
    saldo_atual = saldo
    compras_realizadas = 0
    
    while True:
        print(f"\n--- Saldo atual: R$ {saldo_atual:.2f} ---")
        
        continuar = input("Deseja fazer uma compra? (s/n): ").lower()
        if continuar != 's':
            break
        
        sucesso, novo_saldo = sistema_caixa_individual(saldo_atual)
        saldo_atual = novo_saldo
        
        if sucesso:
            compras_realizadas += 1
    
    print(f"\n--- RELATÓRIO FINAL ---")
    print(f"Cliente: {nome_cliente}")
    print(f"Saldo inicial: R$ {saldo:.2f}")
    print(f"Saldo final: R$ {saldo_atual:.2f}")
    print(f"Compras realizadas: {compras_realizadas}")
    print("Obrigado pela preferência!")

def sistema_caixa_individual(saldo):
    """
    Versão individual do sistema de caixa que recebe saldo como parâmetro
    """
    produtos = {
        1: {"nome": "Camiseta", "preco": 29.90},
        2: {"nome": "Calça Jeans", "preco": 89.90},
        3: {"nome": "Tênis", "preco": 129.90}
    }
    
    print("\n--- PRODUTOS DISPONÍVEIS ---")
    for codigo, produto in produtos.items():
        print(f"{codigo} - {produto['nome']}: R$ {produto['preco']:.2f}")
    
    while True:
        try:
            codigo_produto = int(input("Digite o código do produto (1-3): "))
            
            if codigo_produto not in produtos:
                print("Código inválido! Escolha entre 1, 2 ou 3.")
                continue
            
            quantidade = int(input("Digite a quantidade: "))
            
            if quantidade <= 0:
                print("Quantidade deve ser maior que zero!")
                continue
                
            break
            
        except ValueError:
            print("Por favor, digite números válidos!")
    
    produto_escolhido = produtos[codigo_produto]
    total = produto_escolhido["preco"] * quantidade
    
    print(f"\n--- RESUMO DO PEDIDO ---")
    print(f"Produto: {produto_escolhido['nome']}")
    print(f"Quantidade: {quantidade}")
    print(f"Total: R$ {total:.2f}")
    print(f"Saldo disponível: R$ {saldo:.2f}")
    
    if saldo >= total:
        saldo_final = saldo - total
        print(f"\n✅ COMPRA APROVADA!")
        print(f"Saldo final: R$ {saldo_final:.2f}")
        return True, saldo_final
    else:
        falta = total - saldo
        print(f"\n❌ COMPRA RECUSADA!")
        print(f"Faltam: R$ {falta:.2f}")
        return False, saldo

# Teste local
if __name__ == "__main__":
    sistema_caixa()