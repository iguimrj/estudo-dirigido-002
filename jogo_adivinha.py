def jogo_adivinha():
    """
    Função que implementa um jogo de adivinhação onde o jogador
    tenta acertar um número secreto entre 0 e 10.
    
    Retorna:
        int: Número de tentativas utilizadas
    """
    segredo = 7
    tentativas = 0
    
    print("=== Jogo de Adivinhação ===")
    print("Tente adivinhar o número secreto entre 0 e 10!")
    
    while True:
        chute = int(input("Adivinhe o número (0-10): "))
        tentativas += 1
        
        if chute == segredo:
            print("Acertou! 🎉")
            break
        elif chute < segredo:
            print("Muito baixo! ⬆️")
        else:
            print("Muito alto! ⬇️")
    
    print(f"Você acertou em {tentativas} tentativa(s)!")
    return tentativas

import random

def jogo_adivinha_aleatorio():
    """
    Versão do jogo com número secreto aleatório entre 0 e 10
    """
    segredo = random.randint(0, 10)
    tentativas = 0
    
    print("=== Jogo de Adivinhação (Modo Aleatório) ===")
    print("Tente adivinhar o número secreto entre 0 e 10!")
    
    while True:
        try:
            chute = int(input("Adivinhe o número (0-10): "))
            
            if chute < 0 or chute > 10:
                print("Por favor, digite um número entre 0 e 10!")
                continue
                
            tentativas += 1
            
            if chute == segredo:
                print("Acertou! 🎉")
                break
            elif chute < segredo:
                print("Muito baixo! ⬆️")
            else:
                print("Muito alto! ⬇️")
                
        except ValueError:
            print("Por favor, digite um número válido!")
    
    print(f"Você acertou em {tentativas} tentativa(s)!")
    return tentativas

# Teste local (opcional)
if __name__ == "__main__":
    jogo_adivinha()