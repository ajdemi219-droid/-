# try:
#     a = int(input("Биринчи сан: "))
#     b = int(input("Экинчи сан: "))
#     amal = input(" (+, -, *, /): ")

#     if amal == "+":
#         print( a + b)
#     elif amal == "-":
#         print( a - b)
#     elif amal == "*":
#         print(a * b)
#     elif amal == "/":
#         print( a / b)
#     else:
#         print("Туура эмес : амал туура эмес")
# except ValueError:
#     print("Туура эмес: сан жазыңыз")
# except ZeroDivisionError:
#     print("Туура эмес : нөлгө бөлүүгө болбойт")

# import random

# kokustuk_san = random.randint(1, 100)
# print(f"1ден 100гө чейинки кокустук сан: {kokustuk_san}")

# import math

# san = float(input("Сан киргизиңиз: "))

# if san >= 0:
#     tamyr = math.sqrt(san)
#     print(f"{san} санынын квадраттык тамыры: {tamyr}")
# else:
#     print("Терс сандан чыныгы квадраттык тамыр чыкпайт!")


# import random

# # Компьютер 1ден 10го чейин бир сан тандайт
# qupuia_san = random.randint(1, 10)
# boljo = int(input("1ден 10го чейин бир сан тапкыла: "))

# if boljo == qupuia_san:
#   print("Азаматсың! Туура таптың!")
# else:
#   (f"Таба албай калдың. Мен {qupuia_san} санын ойлогом.")

# import random
# a = random.randint(1,6)
# print("Рандом сан",a)

# import random 
# kokustuk_san = random.randint(100,1000)
# print("Рандом сан",kokustuk_san)

# import math
# print(math.ceil(7.3))
# print(math.floor(7.3))

# import math
# san = float(input(" болчок сан киргиз:"))
# a = math.ceil(san)
# b = math.floor(san)
# print("Ойдо кароо тегеректоо", a)
# print("Ылдый карай тегеректоо" , b)

# тапшырма 1

# import random
# for i in range(5):
#     a = random.randint(1,6)
#     b = random.randint(1,6)
#     if a < b:
#         print(f'Сиздин сан {a} жана {b}, b тарап утту! ')
#     elif a > b:
#         print(f"Сиздин сан {a} жана {b}, а тарап утту!") 
#     else:
#         print(f"Сиздин сан {a}жана {b},")   


# import math
# N = int(input('Товарлар саны:'))
# K = int(input('Бир кутуга батчуу товар саны:'))

# if N <= 0 or K <= 0:
#     print('Туура эмес сан киргизилди.')
# else:
#     kutu = math.ceil(N / K)
#     print(f'Сизге {kutu} куту керек.')

# import random
# tuura = 0
# for i in range(1, 6):
#     a = random.randint(1, 20)
#     b = random.randint(1, 20)
#     if int(input(f"{a} + {b} =  ")) == a + b:
#         tuura += 1
# print(f"Туура: {tuura}/5, пайыз: {tuura / 5 * 100}%")


# import random
# chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
# length = int(input("сырсөз узундугун киргиз: "))
# password = "".join(random.choice(chars) for _ in range(length))
# print("сырсөз:", password)


# import math
# R = float(input("Радиусун киргиз: "))
# L = 2 * math.pi * R
# S = math.pi * R ** 2
# print(f"Айлананын узундугу: {L:.2f}")
# print(f"Айлананын аянты: {S:.2f}")


# import math

# a = float(input("Кубдун кыры (a): "))

# hajim = math.pow(a, 3)          # V = a³
# bet_ayanty = 6 * math.pow(a, 2)  # S = 6a²

# print(f"Кубдун көлөмү: {round(hajim, 2)}")
# print(f"Толук бетинин аянты: {round(bet_ayanty, 2)}")


# import random

# cards = ["Туз", "Король", "Дама", "Валет", "10", "9"]

# random.shuffle(cards)   # тизмени ордунда аралаштырат

# print("Эң үстүндөгү 3 карта:", cards[:3])


# import math

# P = float(input("Салынган сумма (P): "))
# r = float(input("Жылдык пайыздык чен (r %): "))
# t = float(input("Мөөнөтү (t жыл): "))

# A = P * math.pow(1 + r / 100, t)

# print(f"Жыйынтык сумма: {round(A, 2)} сом")
# print(f"Пайда: {round(A - P, 2)} сом")
