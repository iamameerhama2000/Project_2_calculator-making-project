#calculator for Add, Sub, Multiplication and Divsion
def Add(x,y):
    z=x+y
    return z
def Subtract(x,y):
    z=x-y
    return z
def Multiplication(x,y):
    z=x*y
    return z
def Division(x,y):
    z=x/y
    return z
while True:
    print('select the number: ')
    print('1.Add()')
    print('2.Subtract()')
    print('3.Multiplication()')
    print('4.Division()')
    number=input('(1,2,3,4) select : ')
    if number in ('1','2','3','4'):
        x=float(input('enter the first number: '))
        y=float(input('enter the second number: '))
        if number=='1':
            print(x,'+',y,'=',Add(x,y))
        elif number=='2':
            print(x, '-', y, '=', Subtract(x,y))
        elif number=='3':
            print(x, '*', y, '=', Multiplication(x,y))
        elif number=='4':
            print(x, '/', y, '=', Division(x,y))
        Again=input('do you want to continous? y or n: ')
        if Again=='n':
            break
    else:
        print('invalide input!'.upper())





