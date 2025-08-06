import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from configuracion import ejecutar_consulta

def obtener_todas_canciones():
    """Obtener todas las canciones con información completa"""
    query = """
    SELECT 
        c.id_cancion, c.titulo_cancion, c.duracion, c.genero_cancion,
        a.nombre_artista, al.titulo_album,
        COUNT(r.id_reproduccion) as reproducciones
    FROM cancion c
    JOIN artista a ON c.id_artista = a.id_artista
    LEFT JOIN album al ON c.id_album = al.id_album
    LEFT JOIN reproduccion r ON c.id_cancion = r.id_cancion
    GROUP BY c.id_cancion, c.titulo_cancion, c.duracion, c.genero_cancion,
             a.nombre_artista, al.titulo_album
    ORDER BY reproducciones DESC, c.titulo_cancion
    """
    return ejecutar_consulta(query)

def buscar_canciones(filtro_texto="", filtro_genero="", filtro_artista=""):
    """Buscar canciones con filtros múltiples"""
    query = """
    SELECT 
        c.id_cancion, c.titulo_cancion, c.duracion, c.genero_cancion,
        a.nombre_artista, al.titulo_album,
        COUNT(r.id_reproduccion) as reproducciones
    FROM cancion c
    JOIN artista a ON c.id_artista = a.id_artista
    LEFT JOIN album al ON c.id_album = al.id_album
    LEFT JOIN reproduccion r ON c.id_cancion = r.id_cancion
    WHERE (c.titulo_cancion ILIKE %s OR a.nombre_artista ILIKE %s)
    """
    params = [f'%{filtro_texto}%', f'%{filtro_texto}%']
    
    if filtro_genero:
        query += " AND c.genero_cancion = %s"
        params.append(filtro_genero)
    
    if filtro_artista:
        query += " AND a.nombre_artista = %s"
        params.append(filtro_artista)
        
    query += """
    GROUP BY c.id_cancion, c.titulo_cancion, c.duracion, c.genero_cancion,
             a.nombre_artista, al.titulo_album
    ORDER BY reproducciones DESC, c.titulo_cancion
    """
    return ejecutar_consulta(query, params)

def obtener_top_canciones(limite=10):
    """Obtener las canciones más reproducidas"""
    query = """
    SELECT 
        c.titulo_cancion, a.nombre_artista, 
        COUNT(r.id_reproduccion) as reproducciones
    FROM cancion c
    JOIN artista a ON c.id_artista = a.id_artista
    JOIN reproduccion r ON c.id_cancion = r.id_cancion
    GROUP BY c.id_cancion, c.titulo_cancion, a.nombre_artista
    ORDER BY reproducciones DESC
    LIMIT %s
    """
    return ejecutar_consulta(query, (limite,))

def obtener_canciones_por_genero():
    """Obtener cantidad de canciones por género"""
    query = """
    SELECT genero_cancion, COUNT(*) as total_canciones
    FROM cancion 
    WHERE genero_cancion IS NOT NULL
    GROUP BY genero_cancion 
    ORDER BY total_canciones DESC
    """
    return ejecutar_consulta(query)

def contar_total_canciones():
    """Contar el total de canciones"""
    query = "SELECT COUNT(*) as total FROM cancion"
    return ejecutar_consulta(query)