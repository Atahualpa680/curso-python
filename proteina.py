proteina_mes_kg = float(input("¿Cuántos kg de proteína consumes al mes?: "))
gramos_dia = (proteina_mes_kg * 1000) / 30
print("----------------------------------------")
print(f"Consumo mensual: {proteina_mes_kg} kg")
print(f"Equivalente diario aproximado: {gramos_dia:.1f} gramos al día")