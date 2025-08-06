import psycopg2
import pandas as pd
import streamlit as st

@st.cache_resource
def obtener_conexion():
    """Configuración de conexión a PostgreSQL"""
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="streaming_db",
            user="postgres", 
            password="123456",
            port="5432"
        )
        return conn
    except Exception as e:
        st.error(f"Error conectando a la base de datos: {e}")
        # Si falla la conexión real, usar datos simulados
        return None

def ejecutar_consulta(query, params=None):
    """Ejecutar consulta SQL y devolver DataFrame"""
    try:
        conn = obtener_conexion()
        if conn:
            df = pd.read_sql_query(query, conn, params=params)
            conn.close()
            return df
        else:
            # Datos simulados si no hay conexión a BD
            return obtener_datos_simulados(query)
    except Exception as e:
        st.error(f"Error ejecutando consulta: {e}")
        return obtener_datos_simulados(query)

def obtener_datos_simulados(query):
    """Datos simulados para cuando no hay conexión a BD"""
    
    # Usuarios simulados
    if "FROM usuario" in query:
        n = 5
        return pd.DataFrame({
            'id_usuario': [1, 2, 3, 4, 5],
            'nombre': ['Carlos Mendoza', 'Ana Gómez', 'Luis Fernández', 'María Ruiz', 'Sofía Martínez'],
            'correo': ['carlos1@mail.com', 'ana2@mail.com', 'luis3@mail.com', 'maria4@mail.com', 'sofia5@mail.com'],
            'pais': ['México', 'Argentina', 'España', 'Colombia', 'Chile'],
            'edad': [28, 34, 22, 30, 25],
            'suscripcion_activa': [True, True, False, True, True],
            'fecha_registro': pd.to_datetime(['2024-01-10', '2023-12-05', '2024-02-20', '2024-01-25', '2024-03-01']),
            'total': [25]*n  # Para COUNT
        })
    
    # Artistas simulados
    elif "FROM artista" in query:
        n = 5
        return pd.DataFrame({
            'id_artista': [1, 2, 3, 4, 5],
            'nombre_artista': ['Coldplay', 'Dua Lipa', 'The Weeknd', 'Shakira', 'Bad Bunny'],
            'pais_artista': ['Reino Unido', 'Reino Unido', 'Canadá', 'Colombia', 'Puerto Rico'],
            'anio_debut': [1996, 2015, 2010, 1990, 2016],
            'total_albums': [5, 3, 4, 8, 6],
            'total_canciones': [15, 12, 18, 25, 22],
            'total': [25]*n  # Para COUNT
        })
    
    # Canciones simuladas
    elif "FROM cancion" in query:
        n = 5
        return pd.DataFrame({
            'id_cancion': [1, 2, 3, 4, 5],
            'titulo_cancion': ['Yellow', 'Don\'t Start Now', 'Blinding Lights', 'Whenever, Wherever', 'Safaera'],
            'nombre_artista': ['Coldplay', 'Dua Lipa', 'The Weeknd', 'Shakira', 'Bad Bunny'],
            'titulo_album': ['Parachutes', 'Future Nostalgia', 'After Hours', 'Laundry Service', 'YHLQMDLG'],
            'genero_cancion': ['Rock', 'Pop', 'R&B', 'Pop Latino', 'Reggaeton'],
            'duracion': ['00:04:29', '00:03:03', '00:03:20', '00:03:17', '00:05:13'],
            'reproducciones': [150, 200, 300, 180, 250],
            'total': [25]*n  # Para COUNT
        })
    
    # Datos por defecto
    else:
        return pd.DataFrame({'total': [25]})