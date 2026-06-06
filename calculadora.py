# 🧮 CALCULADORA EN BUCLE

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return None
    return a / b

while True:
    print("\n=== 🧮 MI CALCULADORA ===")
    print("1. Suma (+)")
    print("2. Resta (-)")
    print("3. Multiplicación (*)")
    print("4. División (/)")
    print("5. Salir")

    opcion = input("Elige una opción (1-5): ")

    if opcion == "5":
        print("👋 ¡Gracias por usar la calculadora!")
        break

    if opcion not in ["1", "2", "3", "4"]:
        print("⚠️ Opción no válida.")
        continue

    try:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))

        if opcion == "1":
            resultado = sumar(num1, num2)
            print(f"✅ {num1} + {num2} = {resultado}")

        elif opcion == "2":
            resultado = restar(num1, num2)
            print(f"✅ {num1} - {num2} = {resultado}")

        elif opcion == "3":
            resultado = multiplicar(num1, num2)
            print(f"✅ {num1} × {num2} = {resultado}")

        elif opcion == "4":
            resultado = dividir(num1, num2)

            if resultado is None:
                print("❌ Error: No se puede dividir entre cero.")
            else:
                print(f"✅ {num1} ÷ {num2} = {resultado}")

    except ValueError:
        print("⚠️ Debes ingresar números válidos.")