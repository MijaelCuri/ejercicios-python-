numero=int(input("ingrese un numero:  "))
if numero < 10:
    print("FRIO")
elif numero >= 10 and numero <= 25:
    print("TEMPLADO")
else:
    print("CALIENTE")