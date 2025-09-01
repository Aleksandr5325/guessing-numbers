from random import *
def proverka(n):
    if n.isdigit():
        if 1<=int(n)<=100:
            return True
        else:
            return False
    else:
        return False
print('Добро пожаловать в числовую угадайку')
flag=True
while flag==True:
    print('введите число от 1 до 100')
    n=randint(1, 100)
    k=0
    while True:
        num=input()
        if proverka(num):
            num=int(num)
            if num<n:
                print('Ваше число меньше загаданного, попробуйте еще разок')
                k+=1
                continue
            elif num>n:
                print('Ваше число больше загаданного, попробуйте еще разок')
                k+=1
                continue
            elif num==n:
                k+=1
                print(f'Вы угадали за {k} попыток, поздравляем!')
                print('Спасибо, что играли в числовую угадайку. Еще увидимся...')
                break
        else:
            print('А может быть все-таки введем целое число от 1 до 100?')
            continue
    print('Хотите сыграть еще раз(да или нет)?')
    otvet=input()
    if otvet=='ДА' or otvet=='да' or otvet=='Да' or otvet=='lf':
        flag=True
    else:
        flag=False


