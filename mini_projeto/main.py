from caixa import sistema_caixa, sistema_caixa_multiplo

def main():
    """
    Sistema principal que gerencia o caixa da loja
    """
    print("=== LOJA VIRTUAL ===")
    
    while True:
        print("\nEscolha o modo de operação:")
        print("1 - Compra única")
        print("2 - Múltiplas compras")
        print("3 - Sair")
        
        opcao = input("Digite sua opção: ")
        
        if opcao == "1":
            print("\n" + "="*40)
            sistema_caixa()
            
        elif opcao == "2":
            print("\n" + "="*40)
            sistema_caixa_multiplo()
            
        elif opcao == "3":
            print("Obrigado por usar nosso sistema! 👋")
            break
            
        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()