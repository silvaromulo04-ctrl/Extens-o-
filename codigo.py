import random
from time import sleep

print('\033[34mOLÁ HUMANO!!...')
sleep(0.5)
print('VAMOS JOGAR UM JOGO...')
sleep(0.8)
print('ESTOU PENSANDO EM UM NÚMERO.. ENTRE 1 E 100... TENTE ADIVINHAR!!\033[m')
sleep(0.8)
p = sleep(0.8)
nia = random.randint(1,100)
r = 0
t = 1

while r != nia:
    r = int(input('\033[1mAdivinhe o número do computador:\033[m '))
    if r >= nia:
        dif = r - nia
    else:
        dif = nia - r
    if r < nia:
        if dif >= 10:
            print('\033[34mESTÁ LONGE... MAIS...\033[m',end='')
        else:
            print('\033[34mUM POUCO MAIS...\033[m',end='')
    if r > nia:
        if dif >= 10:
            print('\033[34mESTÁ LONGE... MENOS...\033[m',end='')
        else:
            print('\033[34mUM POUCO MENOS...\033[m',end='')
    if r != nia:
        print('\033[34mERROU!\033[m \033[1mtente novamente\033[m')
        t +=1
print('\033[34mHAHAHA...\033[m\033[34mACERTOU! \033[33ma maquina pensou em \033[32m{}\033[m. \033[33mVocê acertou em \033[35m{} tentativas\033[m '.format(r, t))
