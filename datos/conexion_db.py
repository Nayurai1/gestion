from configuracion import ejecutar_consulta

def obtener_usuario_por_email(email):
    """Obtener datos de un usuario por su email"""
    query = "SELECT * FROM usuario WHERE correo = %s"
    return ejecutar_consulta(query, (email,))

def obtener_estadisticas_usuario(id_usuario):
    """Obtener estadísticas de actividad de un usuario"""
    query = """
    SELECT 
        COUNT(DISTINCT r.id_cancion) as canciones_reproducidas,
        COUNT(r.id_reproduccion) as total_reproducciones,
        COUNT(DISTINCT p.id_playlist) as playlists_creadas
    FROM usuario u
    LEFT JOIN reproduccion r ON u.id_usuario = r.id_usuario  
    LEFT JOIN playlist p ON u.id_usuario = p.id_usuario
    WHERE u.id_usuario = %s
    GROUP BY u.id_usuario
    """
    return ejecutar_consulta(query, (id_usuario,))

def obtener_paises_usuarios():
    """Obtener lista de países de usuarios"""
    query = "SELECT DISTINCT pais FROM usuario WHERE pais IS NOT NULL ORDER BY pais"
    return ejecutar_consulta(query)

def obtener_generos_canciones():
    """Obtener lista de géneros de canciones"""
    query = "SELECT DISTINCT genero_cancion FROM cancion WHERE genero_cancion IS NOT NULL ORDER BY genero_cancion"
    return ejecutar_consulta(query)

def obtener_nombres_artistas():
    """Obtener lista de nombres de artistas"""
    query = "SELECT DISTINCT nombre_artista FROM artista ORDER BY nombre_artista"
    return ejecutar_consulta(query)