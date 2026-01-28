import math
def sum(): # сумма
    a = int(input("first number"))
    b = int(input("second number"))
    print(a+b)
def vach(): #вычитание
    a = int(input("first number"))
    b = int(input("second number"))
    print(a-b)
def delen(): # умножение
    a = int(input("first number"))
    b = int(input("second number"))
    print(a/b)
def umng(): #деление
    a = int(input("first number"))
    b = int(input("second number"))
    print(a*b)
def ctep(): #степень
    a = int(input("first number"))
    b = int(input("second number"))
    print(a**b)
def fot(): #остаток от деления
    a = int(input("first number"))
    b = int(input("second number"))
    print(a%b)
def led(): #площадь круга
    r = float(input('print radius'))
    print (math.pi * (r**2))
def sin(): #синус. указывается в радианах
    g = int(input('print number'))
    print(math.sin(g))
def tan(): #тангенс. указывается в радианах
    g = int(input('print number'))
    print(math.tan(g))
def cos(): #косинус. указывается в радианах
    g = int(input('print number'))
    print(math.cos(g))
def kor(): #квадратный корень
    g = int(input('print number'))
    print(math.sqrt(g))
def sin_ob(): # обратный гиперболический синус . указывается в радианах
    g = int(input('print number'))
    print(math.asinh(g))
def cos_ob(): #обратный гиперболический косинус. указывается в радианах
    g = int(input('print number'))
    print(math.acosh(g))
def tan_h(): #обратный гиперболический тангенс. указывается в радианах
    g = int(input('print number'))
    print(math.tanh(g))
def rad(): # конвертирует градусы в радианы..
    g = int(input('print number'))
    print(math.radians(g))

while True:
    print('0. end work 1.summa; 2.subtraction;\n3.multiplication 4.division \n5.degree 6.remainder of division \n7.area of circle'
          '8.sinus \n9.tangens 10.cosines \n11.root 12.hyperbolic sinus \n13.hyperbolic cosines 14.hyperbolic tangens /n 15.Converts degrees to radians.')
    menu = int(input("print number function ")) # Меню с функциями
    if menu == 0:  # Вызов функций
        break
    elif menu == 1:
        sum()
    elif menu == 2:
        vach()
    elif menu == 3:
        delen()
    elif menu == 4:
        umng()
    elif menu == 5:
        ctep()
    elif menu == 6:
        fot()
    elif menu == 7:
        led()
    elif menu == 8:
        sin()
    elif menu == 9:
        tan()
    elif menu == 10:
        cos()
    elif menu == 11:
        kor()
    elif menu == 12:
        sin_ob()
    elif menu == 13:
        cos_ob()
    elif menu == 14:
        tan_h()
    elif menu == 15:
        rad()
print('end of program.')
