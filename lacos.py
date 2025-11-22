# Laços

continua = 's' 

while continua == 's':
    idade = int(input("Qual sua idade? "))
    
    if idade >= 18:
        print("Entrada permitida.")
    elif idade >= 16:
        print("Precisa de autorização.")
    else:
        print("Entrada negada.")
    

    continua = input("Deseja continuar? (s/n): ").lower()
