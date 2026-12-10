print("==================================================")
print("                 mi calculadora                   ")
print("==================================================")

while True:
    print("")
    print("¿que operacion deseas realizar?")
    print("1.sumar")
    print("2.restar")
    print("3.multiplicar")
    print("4.simplificar")
    print("5.salir")
    print("- - - - - - - - - - - - - - - - - -")
    opcion =input("elige una opcion")

    if opcion =="1":
        num1 = input("ingrese el primer numero")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero")
        num2 = input(num2)
        print("elrepuestade la suma es:",num1+num2)
    elif opcion =="2":
        num1 = input("ingrese el primer numero")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero")
        num2 = int(num2)
        print("larepuesta de la resta es",num1-num2)
    elif opcion =="3":
        num1 = input("ingrese el primer numero")
        num1 = int(num1)
        num2 = input("ingrese el segumdo numero")
        num2 = int(num2)
        print("la repuesta de la multiplicacion es",num1*num2)
    elif opcion =="4":
        num1     = input("ingrese el primer numero")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero")
        num2 = int(num2)
        print("la repuesta de la simplificasion es",num1**num2)
    elif opcion =="5":
        print("!gracias por usar mi calculadora¡")
        break

    else:
        print("opcion incorrecta intenta nuevamente")


    print("================================")
    print("           hasta pronto         ")
    print("================================")