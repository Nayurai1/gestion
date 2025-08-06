import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from configuracion import ejecutar_consulta

def obtener_todos_usuarios():
    """Obtener todos los usuarios con su información básica"""
    query = """
    SELECT 
        id_usuario, nombre, correo, pais, edad, 
        suscripcion_activa, fecha_registro
    FROM usuario 
    ORDER BY nombre
    """
    return ejecutar_consulta(query)

def buscar_usuarios(filtro_texto="", filtro_pais=""):
    """Buscar usuarios por nombre/correo y país"""
    query = """
    SELECT 
        id_usuario, nombre, correo, pais, edad, 
        suscripcion_activa, fecha_registro
    FROM usuario 
    WHERE (nombre ILIKE %s OR correo ILIKE %s)
    """
    params = [f'%{filtro_texto}%', f'%{filtro_texto}%']
    
    if filtro_pais:
        query += " AND pais = %s"
        params.append(filtro_pais)
        
    query += " ORDER BY nombre"
    return ejecutar_consulta(query, params)

def obtener_usuarios_por_pais():
    """Obtener cantidad de usuarios por país"""
    query = """
    SELECT pais, COUNT(*) as total_usuarios
    FROM usuario 
    WHERE pais IS NOT NULL
    GROUP BY pais 
    ORDER BY total_usuarios DESC
    """
    return ejecutar_consulta(query)

def obtener_usuarios_activos():
    """Obtener usuarios con suscripción activa"""
    query = """
    SELECT 
        nombre, correo, pais, fecha_registro
    FROM usuario 
    WHERE suscripcion_activa = TRUE
    ORDER BY fecha_registro DESC
    """
    return ejecutar_consulta(query)

def contar_total_usuarios():
    """Contar el total de usuarios registrados"""
    query = "SELECT COUNT(*) as total FROM usuario"
    return ejecutar_consulta(query)