from jogo_adivinha import jogo_adivinha, jogo_adivinha_aleatorio

def main():
    """
    Função principal que gerencia o fluxo do programa
    """
    print("Bem-vindo ao Jogo de Adivinhação!")
    
    while True:
        print("\nEscolha uma opção:")
        print("1 - Jogo com número fixo (7)")
        print("2 - Jogo com número aleatório")
        print("3 - Sair")
        
        opcao = input("Digite sua opção: ")
        
        if opcao == "1":
            tentativas = jogo_adivinha()
            print(f"Fim do jogo! Tentativas: {tentativas}")
            
        elif opcao == "2":
            tentativas = jogo_adivinha_aleatorio()
            print(f"Fim do jogo! Tentativas: {tentativas}")
            
        elif opcao == "3":
            print("Obrigado por jogar! Até mais! 👋")
            break
            
        else:
            print("Opção inválida! Tente novamente.")

# Executar o programa
if __name__ == "__main__":
    main()