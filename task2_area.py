import math

figure=input("введите фигуру ")
figure=figure.strip()
figure=figure.lower()
print(f"фигура: '{figure}'")
if figure == "прямоугольник":
    a=float(input("a"))
    b=    float(input("b"))
    if a>0 and b>0 :
        s=a*b 
        print(f"площадь прямоугольнимка со сторонами {a} и {b} = {s:.2f}") 
        
    else :
        print("число меньше или равно нулю")
elif figure=="треугольник" :
    formula=input("формула 1-основание и высота ; 2-три стороны ?")
    if "1" == formula:
        a =float(input("a"))
        h= float(input("h"))
        if a>0 and h>0:
            s=a*h/2
            print(f"площадь треугольника с основанием {a} и высотой {h}= {s:.2f} ")
        else:
            print("значения равны нулю или меньше нуля") 
    elif "2" == formula:
        a =float(input("a"))
        b= float(input("b"))
        c =float(input("c")) 
        if a>0 and b>0 and c>0:
            if a+b>c and a+c>b and c+b>a :
                p=(a+b+c)/2 
                s=(p*(p-a)*(p-b)*(p-c))**(1/2)
                print(f"площадь круга со сторонаами {a} и {b} и {c} = {s:.2f}")
            else:
                print(f"треугольник не существует")    
        else:
            print("значения равны нулю или меньше нуля")         
elif figure == "круг":
    r=float(input("r="))
    if r>0:
        s =math.pi*r*r
        print(f"площадь круга с радиусом {r}={s:.2f}")      
    else :
        print("радиус должен быть больше нуля")   
else:
    print("фигура не известна")
    