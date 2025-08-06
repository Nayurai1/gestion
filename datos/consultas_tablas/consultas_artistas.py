import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from configuracion import ejecutar_consulta

def obtener_todos_artistas():
    """Obtener todos los artistas con estadísticas"""
    query = """
    SELECT 
        a.id_artista, a.nombre_artista, a.pais_artista, a.anio_debut,
        COUNT(DISTINCT al.id_album) as total_albums,
        COUNT(DISTINCT c.id_cancion) as total_canciones
    FROM artista a
    LEFT JOIN album al ON a.id_artista = al.id_artista
    LEFT JOIN cancion c ON a.id_artista = c.id_artista
    GROUP BY a.id_artista, a.nombre_artista, a.pais_artista, a.anio_debut
    ORDER BY a.nombre_artista
    """
    return ejecutar_consulta(query)

def buscar_artistas(filtro_texto="", filtro_pais=""):
    """Buscar artistas por nombre y país"""
    query = """
    SELECT 
        a.id_artista, a.nombre_artista, a.pais_artista, a.anio_debut,
        COUNT(DISTINCT al.id_album) as total_albums,
        COUNT(DISTINCT c.id_cancion) as total_canciones
    FROM artista a
    LEFT JOIN album al ON a.id_artista = al.id_artista
    LEFT JOIN cancion c ON a.id_artista = c.id_artista
    WHERE a.nombre_artista ILIKE %s
    """
    params = [f'%{filtro_texto}%']
    
    if filtro_pais:
        query += " AND a.pais_artista = %s"
        params.append(filtro_pais)
        
    query += """
    GROUP BY a.id_artista, a.nombre_artista, a.pais_artista, a.anio_debut
    ORDER BY a.nombre_artista
    """
    return ejecutar_consulta(query, params)

def obtener_artistas_por_pais():
    """Obtener cantidad de artistas por país"""
    query = """
    SELECT pais_artista, COUNT(*) as total_artistas
    FROM artista 
    WHERE pais_artista IS NOT NULL
    GROUP BY pais_artista 
    ORDER BY total_artistas DESC
    """
    return ejecutar_consulta(query)

def obtener_artistas_mas_populares(limite=10):
    """Obtener artistas más populares por reproducciones"""
    query = """
    SELECT 
        a.nombre_artista, a.pais_artista,
        COUNT(r.id_reproduccion) as reproducciones_totales
    FROM artista a
    JOIN cancion c ON a.id_artista = c.id_artista
    JOIN reproduccion r ON c.id_cancion = r.id_cancion
    GROUP BY a.id_artista, a.nombre_artista, a.pais_artista
    ORDER BY reproducciones_totales DESC
    LIMIT %s
    """
    return ejecutar_consulta(query, (limite,))

def contar_total_artistas():
    """Contar el total de artistas"""
    query = "SELECT COUNT(*) as total FROM artista"
    return ejecutar_consulta(query)