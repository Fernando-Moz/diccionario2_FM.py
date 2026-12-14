import random

libros_paginas = {
    # ... pega aquí el diccionario completo ...
}

# 1. Objetivo anual aleatorio (ambos extremos incluidos)
objetivo = random.randint(8000, 12000)


def seleccionar(libros, objetivo, mas_largos_primero):
    """Recorre los libros ordenados por páginas y añade cada uno
    si no hace que la suma supere el objetivo. No repite libros."""
    ordenados = sorted(libros.items(), key=lambda t: t[1],
                       reverse=mas_largos_primero)
    seleccion = []
    total = 0
    for titulo, paginas in ordenados:
        if total + paginas <= objetivo:
            seleccion.append((titulo, paginas))
            total += paginas
    return seleccion


# 2. Modalidad "Maratón": empezar por los más cortos
maraton = seleccionar(libros_paginas, objetivo, mas_largos_primero=False)

# 3. Modalidad "Tochos": empezar por los más largos
tochos = seleccionar(libros_paginas, objetivo, mas_largos_primero=True)


def mostrar(nombre, lista):
    print(f"\n=== Modalidad {nombre} ===")
    for titulo, paginas in lista:
        print(f"  - {titulo} ({paginas} págs.)")
    print(f"Cantidad de libros: {len(lista)}")
    print(f"Total de páginas: {sum(p for _, p in lista)}")


# 4. Salida por pantalla
print(f"Objetivo anual de páginas: {objetivo}")
mostrar("Maratón", maraton)
mostrar("Tochos", tochos)