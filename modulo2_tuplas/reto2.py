# Definir catalogo como tupla de subtuplas
catalogo = (
    ("Inception", "Christopher Nolan", 2010, 8.8),
    ("Interstellar", "Christopher Nolan", 2014, 8.6),
    ("Parasite", "Bong Joon-ho", 2019, 8.5),
    ("The Matrix", "Lana Wachowski", 1999, 8.7)
)

# Recorrer catalogo con for desempaquetando los cuatro campos

for titulo, director, anio, puntuacion in catalogo:
    print(f"{titulo}, {director}, {anio}, {puntuacion}")

# Usar operador * para separar primera pelicula del resto

primera, *resto = catalogo

#print("Primera película:", primera)
#print("Resto:", resto)

# Definir buscar_por_director(director)

def buscar_por_director(director_busqueda):
    resultados = tuple(
        peli for peli in catalogo if peli[1] == director_busqueda
    )
    return resultados

# print(buscar_por_director("Bong Joon-ho"))

# Definir obtener_estadisticas(peliculas)

def obtener_estadisticas():
    puntuaciones = [peli[3] for peli in catalogo]
    
    minimo = min(puntuaciones)
    maximo = max(puntuaciones)
    promedio = sum(puntuaciones) / len(puntuaciones)
    
    return (minimo, maximo, promedio)

min_punt, max_punt, prom_punt = obtener_estadisticas()

print("Máxima puntuación: ", max_punt)
print("Mínima puntuación: ", min_punt)
print("Promedio: ", prom_punt)