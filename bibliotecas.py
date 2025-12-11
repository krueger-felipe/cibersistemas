import random
import time
from datetime import datetime

print('Sistema iniciando...')
time.sleep(2)

vendas1 = int(input("Quantidade de números vendidos no primeiro lote: "))
print('...')
time.sleep(2)

vendas2 = int(input('Quantidade de números vendidos no seundo lote: '))
print('Processando ...')
time.sleep(2)

soma = vendas1 + vendas2
agora = datetime.now()
sorteio = random.randint(0, soma)

print('O total de números vendidos foi de: ',soma)
print('...')
time.sleep(2)
print('E o número sorteado foi...')
time.sleep(2)
print(sorteio)
print('Parabéns ao vencedor!')
print('Horário:', agora)