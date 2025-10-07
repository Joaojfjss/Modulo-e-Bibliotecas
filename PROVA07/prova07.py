import random

def lancar_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    total = dado1 + dado2
    return total


for i in range(5):
    resultado = lancar_dados()
    print(f"Lançamento {i+1}: total = {resultado}")
