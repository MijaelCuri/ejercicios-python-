def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir entre cero."
    return a / b

def calculadora():
    while True:
        print("\n--- INGRESE UNA OPCION ---")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")
        
        opcion = input("Selecciona una opción (1-5): ")
        
        if opcion == '5':
            print("¡Hasta luego! Gracias por usar la calculadora.")
            break
            
        if opcion in ['1', '2', '3', '4']:
            try:
                num1 = int(input("Introduce el primer número: "))
                num2 = int(input("Introduce el segundo número: "))
            except ValueError:
                print("Error: Por favor, introduce solo números.")
                continue
            
            if opcion == '1':
                print(f"\n> Resultado: {num1} + {num2} = {sumar(num1, num2)}")
            elif opcion == '2':
                print(f"\n> Resultado: {num1} - {num2} = {restar(num1, num2)}")
            elif opcion == '3':
                print(f"\n> Resultado: {num1} * {num2} = {multiplicar(num1, num2)}")
            elif opcion == '4':
                print(f"\n> Resultado: {num1} / {num2} = {dividir(num1, num2)}")
        else:
            print("Opción no válida. Por favor, selecciona una opción del 1 al 5.")

if __name__ == "__main__":
    calculadora()