# Autor: Santiago González
# 05/08/2026
notas = []

while True:
    entrada = input("Ingresa una nota (o -1 para terminar): ")
    nota = float(entrada)

    if nota == -1:
        break

    if nota < 0 or nota > 100:
        print("Nota fuera de rango, intenta de nuevo.")
        continue

    notas.append(nota)

print()
print(f"Notas ingresadas: {len(notas)}")

if notas:
    promedio = sum(notas) / len(notas)
    print(f"Promedio: {promedio}")
else:
    print("Promedio: 0")
