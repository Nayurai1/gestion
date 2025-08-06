import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'datos'))
from datos.configuracion import ejecutar_consulta
import pandas as pd

def generar_reporte_usuarios():
    """Reporte completo de actividad de usuarios"""
    query = """
    SELECT 
        u.nombre, u.correo, u.pais, u.edad, u.suscripcion_activa,
        COUNT(DISTINCT r.id_cancion) as canciones_diferentes,
        COUNT(r.id_reproduccion) as total_reproducciones,
        COUNT(DISTINCT p.id_playlist) as playlists_creadas
    FROM usuario u
    LEFT JOIN reproduccion r ON u.id_usuario = r.id_usuario
    LEFT JOIN playlist p ON u.id_usuario = p.id_usuario
    GROUP BY u.id_usuario, u.nombre, u.correo, u.pais, u.edad, u.suscripcion_activa
    ORDER BY total_reproducciones DESC
    """
    return ejecutar_consulta(query)

def generar_reporte_artistas():
    """Reporte de popularidad de artistas"""
    query = """
    SELECT 
        a.nombre_artista, a.pais_artista, a.anio_debut,
        COUNT(DISTINCT c.id_cancion) as total_canciones,
        COUNT(DISTINCT al.id_album) as total_albums,
        COUNT(r.id_reproduccion) as reproducciones_totales
    FROM artista a
    LEFT JOIN cancion c ON a.id_artista = c.id_artista
    LEFT JOIN album al ON a.id_artista = al.id_artista
    LEFT JOIN reproduccion r ON c.id_cancion = r.id_cancion
    GROUP BY a.id_artista, a.nombre_artista, a.pais_artista, a.anio_debut
    ORDER BY reproducciones_totales DESC
    """
    return ejecutar_consulta(query)

def generar_reporte_generos():
    """Reporte por géneros musicales"""
    query = """
    SELECT 
        c.genero_cancion,
        COUNT(DISTINCT c.id_cancion) as total_canciones,
        COUNT(r.id_reproduccion) as reproducciones_totales,
        ROUND(AVG(EXTRACT(EPOCH FROM c.duracion)/60), 2) as duracion_promedio_min
    FROM cancion c
    LEFT JOIN reproduccion r ON c.id_cancion = r.id_cancion
    WHERE c.genero_cancion IS NOT NULL
    GROUP BY c.genero_cancion
    ORDER BY reproducciones_totales DESC
    """
    return ejecutar_consulta(query)

def generar_reporte_reproducciones():
    """Reporte de reproducciones por dispositivo y ubicación"""
    query = """
    SELECT 
        dispositivo, ubicacion,
        COUNT(*) as total_reproducciones,
        COUNT(DISTINCT id_usuario) as usuarios_unicos
    FROM reproduccion
    GROUP BY dispositivo, ubicacion
    ORDER BY total_reproducciones DESC
    """
    return ejecutar_consulta(query)

def generar_estadisticas_generales():
    """Estadísticas generales del sistema"""
    query = """
    SELECT 
        (SELECT COUNT(*) FROM usuario) as total_usuarios,
        (SELECT COUNT(*) FROM artista) as total_artistas,
        (SELECT COUNT(*) FROM cancion) as total_canciones,
        (SELECT COUNT(*) FROM playlist) as total_playlists,
        (SELECT COUNT(*) FROM reproduccion) as total_reproducciones
    """
    return ejecutar_consulta(query)

def obtener_tendencias_por_mes():
    """Obtener tendencias de registro de usuarios por mes"""
    query = """
    SELECT 
        DATE_TRUNC('month', fecha_registro) as mes,
        COUNT(*) as nuevos_usuarios
    FROM usuario
    GROUP BY DATE_TRUNC('month', fecha_registro)
    ORDER BY mes DESC
    """
    return ejecutar_consulta(query)