def volume_of_sphere(pi,r):
    a=4/3*pi*r**3
    return a
def volume_of_cube(side):
    a=side*side*side
    return a
def area_of_rectangle(length,width):
    a=length*width
    return a
def area_of_triangle(base,height):
    a=base*height/2
    return a
def arithmetic(a,n,d):
    t=a + (n - 1) * d
    return t

def factorial(number):
    i=1
    product=1
    while i<=number:
        product=product*i
        i+=1
    return product

pi=3.14

while True:
    choose = int(input("1.factorial\n2.arithmetic\n3.area of triangle\n4.area of rectangle\n"
                       "5.volume of cube\n6.volume of sphere\n0.exit\n"))
    if choose==1:
        number = int(input("enter any number you would like\n"))
        print(factorial(number),"\n")
    elif choose==2:
        a = int(input("enter any number\n"))
        n = int(input("enter a final number\n"))
        d = int(input("enter by how many you want to increase this number\n"))
        print(arithmetic(a, n, d),"\n")
    elif choose==3:
        base = int(input("enter a number in cm for the base\n"))
        height = int(input("enter a number in cm for the height\n"))
        print(area_of_triangle(base, height), "cm^2\n")
    elif choose==4:
        length = int(input("enter a number for a length\n"))
        width = int(input("enter a number for a width\n"))
        print(area_of_rectangle(length, width), "cm^2\n")
    elif choose==5:
        side = int(input("enter any number in cm for a side\n"))
        print(volume_of_cube(side), "cm^3\n")
    elif choose==6:
        r = int(input("enter any number\n"))
        print(volume_of_sphere(pi,r),"cm^3\n")
    elif choose==0:
        break
    else:
        print("you enter a invalid number")
