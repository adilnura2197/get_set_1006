son = int(input("Son kiriting: "))

if son > 0:
    print(son ** 2)
elif son < 0:
    print(abs(son))
else:
    print("Nol")


a = int(input("1-son: "))
b = int(input("2-son: "))
c = int(input("3-son: "))

if a >= b and a >= c:
    print("Eng katta:", a)
elif b >= a and b >= c:
    print("Eng katta:", b)
else:
    print("Eng katta:", c)


yosh = int(input("Yoshingizni kiriting: "))

if 0 <= yosh <= 12:
    print("Bola")
elif 13 <= yosh <= 17:
    print("O'smir")
elif 18 <= yosh <= 64:
    print("Kattalar")
elif yosh >= 65:
    print("Keksa")
else:
    print("Noto'g'ri yosh")


son = int(input("To'rt xonali son kiriting: "))

yigindi = 0
temp = abs(son)

while temp > 0:
    yigindi += temp % 10
    temp //= 10

if yigindi % 2 == 0:
    print(son * son)
else:
    print(son % 3)
