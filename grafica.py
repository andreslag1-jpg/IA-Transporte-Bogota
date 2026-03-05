import matplotlib.pyplot as plt

issues = {
    "Suba": 3,
    "Portal Norte": 2,
    "Engativa": 2,
    "Transmilenio": 1
}

plt.bar(issues.keys(), issues.values())

plt.title("Problemas detectados en transporte público de Bogotá")

plt.xlabel("Zona")

plt.ylabel("Número de reportes")

plt.show()