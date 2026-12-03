# Nombre del estudiante: Weimer Cuartas Molina
# Grupo: 213022_264
# Programa: Ingeniería de Sistemas
# Fase 5 - Problema 4: Videoteca digital
# Código fuente: autoría propia

# Matriz del catálogo: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
catalogo = [
    ["El Origen", 2010, 9, "Ciencia ficción"],
    ["Coco", 2017, 8, "Animación"],
    ["Titanic", 1997, 8, "Drama"],
    ["Parásitos", 2019, 9, "Suspenso"],
    ["Avatar 2", 2022, 7, "Aventura"],
    ["Toy Story", 1995, 8, "Animación"],
    ["Dune", 2021, 8, "Ciencia ficción"],
    ["Barbie", 2023, 6, "Comedia"],
]

CALIFICACION_MINIMA = float(input("Ingrese la calificación mínima: "))
ANIO_LIMITE = int(input("Ingrese el año límite: "))

def contar_titulos(matriz, calificacion_minima, anio_limite):
   
    contador = 0
    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador = contador + 1
            print("-", titulo[0], "| Año:", anio, "| Calificación:", calificacion, "| Género:", titulo[3])
    return contador


print("--- VIDEOTECA DIGITAL ---")
print("Criterios: calificación >=", CALIFICACION_MINIMA, "y año >=", ANIO_LIMITE)
print("Títulos que cumplen ambos criterios:")
total = contar_titulos(catalogo, CALIFICACION_MINIMA, ANIO_LIMITE)
print("Total de títulos que cumplen ambos criterios:", total)
