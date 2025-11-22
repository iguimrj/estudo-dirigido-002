# Funções

def pode_entrar(idade):
    if idade >= 18:
        return "Entrada permitida."
    elif idade >= 16:
        return "Precisa de autorização."
    else:
        return "Entrada negada."