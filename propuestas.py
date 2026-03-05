def propose_optimizations(issues):

    optimizations = []

    for location, count in issues.items():

        if count >= 2:
            optimizations.append(
                f"Aumentar frecuencia de buses en {location}"
            )

    return optimizations


if __name__ == "__main__":

    issues = {
        'Suba': 3,
        'Portal Norte': 2,
        'Transmilenio': 1,
        'Engativa': 2
    }

    optimizations = propose_optimizations(issues)

    print("Propuestas de optimización:\n")

    for opt in optimizations:
        print(opt)