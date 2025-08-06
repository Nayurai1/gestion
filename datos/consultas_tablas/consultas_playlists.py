import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from configuracion import ejecutar_consulta

def obtener_todas_playlists():
    """Obtener todas las playlists con información del creador"""
    query = """
    SELECT 
        p.id_playlist, p.nombre_playlist, p.descripcion,
        u.nombre as creador,
        COUNT(pc.id_cancion) as total_canciones
    FROM playlist p
    JOIN usuario u ON p.id_usuario = u.id_usuario
    LEFT JOIN playlist_cancion pc ON p.id_playlist = pc.id_playlist
    GROUP BY p.id_playlist, p.nombre_playlist, p.descripcion, u.nombre
    ORDER BY p.nombre_playlist
    """
    return ejecutar_consulta(query)

def obtener_canciones_playlist(id_playlist):
    """Obtener todas las canciones de una playlist específica"""
    query = """
    SELECT 
        c.titulo_cancion, a.nombre_artista, c.duracion, 
        c.genero_cancion, pc.orden
    FROM playlist_cancion pc
    JOIN cancion c ON pc.id_cancion = c.id_cancion
    JOIN artista a ON c.id_artista = a.id_artista
    WHERE pc.id_playlist = %s
    ORDER BY pc.orden
    """
    return ejecutar_consulta(query, (id_playlist,))

def obtener_playlists_usuario(id_usuario):
    """Obtener todas las playlists de un usuario específico"""
    query = """
    SELECT 
        p.id_playlist, p.nombre_playlist, p.descripcion,
        COUNT(pc.id_cancion) as total_canciones
    FROM playlist p
    LEFT JOIN playlist_cancion pc ON p.id_playlist = pc.id_playlist
    WHERE p.id_usuario = %s
    GROUP BY p.id_playlist, p.nombre_playlist, p.descripcion
    ORDER BY p.nombre_playlist
    """
    return ejecutar_consulta(query, (id_usuario,))

def buscar_playlists(filtro_texto=""):
    """Buscar playlists por nombre o descripción"""
    query = """
    SELECT 
        p.id_playlist, p.nombre_playlist, p.descripcion,
        u.nombre as creador,
        COUNT(pc.id_cancion) as total_canciones
    FROM playlist p
    JOIN usuario u ON p.id_usuario = u.id_usuario
    LEFT JOIN playlist_cancion pc ON p.id_playlist = pc.id_playlist
    WHERE (p.nombre_playlist ILIKE %s OR p.descripcion ILIKE %s)
    GROUP BY p.id_playlist, p.nombre_playlist, p.descripcion, u.nombre
    ORDER BY p.nombre_playlist
    """
    params = [f'%{filtro_texto}%', f'%{filtro_texto}%']
    return ejecutar_consulta(query, params)

def contar_total_playlists():
    """Contar el total de playlists"""
    query = "SELECT COUNT(*) as total FROM playlist"
    return ejecutar_consulta(query)