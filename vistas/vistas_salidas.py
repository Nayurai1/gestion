import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

# Agregar paths para importar módulos
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'datos'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'datos', 'consultas_tablas'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'logica'))

from datos.consultas_tablas.consultas_usuarios import *
from datos.consultas_tablas.consultas_artistas import *
from datos.consultas_tablas.consultas_canciones import *
from datos.consultas_tablas.consultas_playlists import *
from logica.logica_reportes import *
from auth import cerrar_sesion

def mostrar_dashboard():
    """Dashboard principal de la aplicación"""
    
    # Sidebar para navegación
    with st.sidebar:
        st.header("🎵 Navegación")
        
        seccion = st.selectbox(
            "Selecciona una sección:",
            ["🏠 Dashboard", "👥 Usuarios", "🎤 Artistas", "🎵 Canciones", "📋 Playlists", "📊 Reportes"]
        )
        
        st.markdown("---")
        
        if st.button("🔓 Cerrar Sesión"):
            cerrar_sesion()
            st.rerun()
    
    # Mostrar contenido según la sección seleccionada
    if seccion == "🏠 Dashboard":
        mostrar_home()
    elif seccion == "👥 Usuarios":
        mostrar_usuarios()
    elif seccion == "🎤 Artistas":
        mostrar_artistas()
    elif seccion == "🎵 Canciones":
        mostrar_canciones()
    elif seccion == "📋 Playlists":
        mostrar_playlists()
    elif seccion == "📊 Reportes":
        mostrar_reportes()

def mostrar_home():
    """Página principal con estadísticas generales"""
    st.header("🏠 Dashboard Principal")
    
    # Obtener estadísticas principales
    total_usuarios = contar_total_usuarios()
    total_artistas = contar_total_artistas()
    total_canciones = contar_total_canciones()
    total_playlists = contar_total_playlists()
    
    # Mostrar métricas en columnas
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="👥 Total Usuarios",
            value=total_usuarios.iloc[0]['total'] if not total_usuarios.empty else 0
        )
    
    with col2:
        st.metric(
            label="🎤 Total Artistas", 
            value=total_artistas.iloc[0]['total'] if not total_artistas.empty else 0
        )
    
    with col3:
        st.metric(
            label="🎵 Total Canciones",
            value=total_canciones.iloc[0]['total'] if not total_canciones.empty else 0
        )
    
    with col4:
        st.metric(
            label="📋 Total Playlists",
            value=total_playlists.iloc[0]['total'] if not total_playlists.empty else 0
        )
    
    st.markdown("---")
    
    # Gráficos principales
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌍 Usuarios por País")
        usuarios_pais = obtener_usuarios_por_pais()
        if not usuarios_pais.empty:
            fig = px.bar(
                usuarios_pais, 
                x='pais', 
                y='total_usuarios',
                title="Distribución de Usuarios por País"
            )
            fig.update_layout(xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No hay datos de usuarios por país disponibles")
    
    with col2:
        st.subheader("🎵 Top 5 Canciones")
        top_canciones = obtener_top_canciones(5)
        if not top_canciones.empty:
            fig = px.pie(
                top_canciones, 
                values='reproducciones', 
                names='titulo_cancion',
                title="Canciones Más Reproducidas"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No hay datos de reproducciones disponibles")

def mostrar_usuarios():
    """Gestión y visualización de usuarios"""
    st.header("👥 Gestión de Usuarios")
    
    # Filtros de búsqueda
    col1, col2, col3 = st.columns(3)
    
    with col1:
        filtro_texto = st.text_input("🔍 Buscar usuario", placeholder="Nombre o email...")
    
    with col2:
        # Obtener países disponibles
        paises = obtener_usuarios_por_pais()
        opciones_pais = [""] + paises['pais'].tolist() if not paises.empty else [""]
        filtro_pais = st.selectbox("🌍 Filtrar por país", opciones_pais)
    
    with col3:
        if st.button("🔄 Limpiar filtros"):
            st.rerun()
    
    # Obtener y mostrar datos
    if filtro_texto or filtro_pais:
        df = buscar_usuarios(filtro_texto, filtro_pais)
        st.info(f"Resultados de búsqueda: {len(df)} usuarios encontrados")
    else:
        df = obtener_todos_usuarios()
        st.info(f"Mostrando todos los usuarios: {len(df)} registros")
    
    # Mostrar tabla de usuarios
    if not df.empty:
        # Formatear la columna de suscripción para mejor visualización
        df_display = df.copy()
        if 'suscripcion_activa' in df_display.columns:
            df_display['suscripcion_activa'] = df_display['suscripcion_activa'].map({
                True: "✅ Activa", 
                False: "❌ Inactiva"
            })
        
        st.dataframe(
            df_display,
            column_config={
                "nombre": "👤 Nombre",
                "correo": "📧 Correo",
                "pais": "🌍 País", 
                "edad": "🎂 Edad",
                "suscripcion_activa": "💳 Suscripción",
                "fecha_registro": "📅 Registro"
            },
            hide_index=True,
            use_container_width=True
        )
        
        # Estadísticas adicionales
        if 'suscripcion_activa' in df.columns:
            col1, col2 = st.columns(2)
            
            with col1:
                activos = df['suscripcion_activa'].sum()
                st.metric("👥 Usuarios Activos", activos)
            
            with col2:
                inactivos = len(df) - activos
                st.metric("😴 Usuarios Inactivos", inactivos)
    else:
        st.warning("No se encontraron usuarios con los filtros aplicados.")

def mostrar_artistas():
    """Gestión y visualización de artistas"""
    st.header("🎤 Gestión de Artistas")
    
    # Filtros de búsqueda
    col1, col2, col3 = st.columns(3)
    
    with col1:
        filtro_texto = st.text_input("🔍 Buscar artista", placeholder="Nombre del artista...")
    
    with col2:
        # Obtener países de artistas
        artistas_pais = obtener_artistas_por_pais()
        opciones_pais = [""] + artistas_pais['pais_artista'].tolist() if not artistas_pais.empty else [""]
        filtro_pais = st.selectbox("🌍 Filtrar por país", opciones_pais)
    
    with col3:
        if st.button("🔄 Limpiar filtros"):
            st.rerun()
    
    # Obtener y mostrar datos
    if filtro_texto or filtro_pais:
        df = buscar_artistas(filtro_texto, filtro_pais)
        st.info(f"Resultados de búsqueda: {len(df)} artistas encontrados")
    else:
        df = obtener_todos_artistas()
        st.info(f"Mostrando todos los artistas: {len(df)} registros")
    
    # Mostrar tabla de artistas
    if not df.empty:
        st.dataframe(
            df,
            column_config={
                "nombre_artista": "🎤 Artista",
                "pais_artista": "🌍 País",
                "anio_debut": "📅 Debut",
                "total_albums": "💿 Álbums",
                "total_canciones": "🎵 Canciones"
            },
            hide_index=True,
            use_container_width=True
        )
        
        # Gráfico de artistas por país
        if 'pais_artista' in df.columns:
            st.subheader("📊 Distribución de Artistas por País")
            pais_count = df['pais_artista'].value_counts()
            fig = px.bar(x=pais_count.index, y=pais_count.values)
            fig.update_layout(xaxis_title="País", yaxis_title="Número de Artistas")
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No se encontraron artistas con los filtros aplicados.")

def mostrar_canciones():
    """Gestión y visualización de canciones"""
    st.header("🎵 Gestión de Canciones")
    
    # Filtros de búsqueda
    col1, col2, col3 = st.columns(3)
    
    with col1:
        filtro_texto = st.text_input("🔍 Buscar canción", placeholder="Título o artista...")
    
    with col2:
        # Obtener géneros disponibles
        generos = obtener_canciones_por_genero()
        opciones_genero = [""] + generos['genero_cancion'].tolist() if not generos.empty else [""]
        filtro_genero = st.selectbox("🎼 Filtrar por género", opciones_genero)
    
    with col3:
        # Obtener artistas disponibles (simulado)
        filtro_artista = st.selectbox("🎤 Filtrar por artista", ["", "Coldplay", "Dua Lipa", "The Weeknd", "Shakira", "Bad Bunny"])
    
    # Botón para limpiar filtros
    if st.button("🔄 Limpiar todos los filtros"):
        st.rerun()
    
    # Obtener y mostrar datos
    if filtro_texto or filtro_genero or filtro_artista:
        df = buscar_canciones(filtro_texto, filtro_genero, filtro_artista)
        st.info(f"Resultados de búsqueda: {len(df)} canciones encontradas")
    else:
        df = obtener_todas_canciones()
        st.info(f"Mostrando todas las canciones: {len(df)} registros")
    
    # Mostrar tabla de canciones
    if not df.empty:
        st.dataframe(
            df,
            column_config={
                "titulo_cancion": "🎵 Canción",
                "nombre_artista": "🎤 Artista",
                "titulo_album": "💿 Álbum",
                "genero_cancion": "🎼 Género",
                "duracion": "⏱️ Duración",
                "reproducciones": "▶️ Reproducciones"
            },
            hide_index=True,
            use_container_width=True
        )
        
        # Gráfico de géneros más populares
        if 'genero_cancion' in df.columns:
            st.subheader("📊 Distribución por Géneros")
            genero_count = df['genero_cancion'].value_counts()
            fig = px.pie(values=genero_count.values, names=genero_count.index)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No se encontraron canciones con los filtros aplicados.")

def mostrar_playlists():
    """Gestión y visualización de playlists"""
    st.header("📋 Gestión de Playlists")
    
    # Obtener todas las playlists
    df = obtener_todas_playlists()
    
    if not df.empty:
        st.info(f"Total de playlists disponibles: {len(df)}")
        
        # Selector para ver detalles de una playlist
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("📋 Lista de Playlists")
            
            playlist_seleccionada = st.selectbox(
                "🎵 Seleccionar playlist:",
                options=df['id_playlist'].tolist(),
                format_func=lambda x: df[df['id_playlist']==x]['nombre_playlist'].iloc[0]
            )
            
            # Mostrar tabla de playlists
            st.dataframe(
                df,
                column_config={
                    "nombre_playlist": "📋 Playlist",
                    "descripcion": "📝 Descripción", 
                    "creador": "👤 Creador",
                    "total_canciones": "🎵 Canciones"
                },
                hide_index=True,
                use_container_width=True
            )
        
        with col2:
            if playlist_seleccionada:
                nombre_playlist = df[df['id_playlist']==playlist_seleccionada]['nombre_playlist'].iloc[0]
                st.subheader(f"🎵 Canciones en: {nombre_playlist}")
                
                # Obtener canciones de la playlist seleccionada
                canciones_playlist = obtener_canciones_playlist(playlist_seleccionada)
                
                if not canciones_playlist.empty:
                    st.dataframe(
                        canciones_playlist,
                        column_config={
                            "titulo_cancion": "🎵 Canción",
                            "nombre_artista": "🎤 Artista",
                            "genero_cancion": "🎼 Género",
                            "duracion": "⏱️ Duración",
                            "orden": "#️⃣ Orden"
                        },
                        hide_index=True,
                        use_container_width=True
                    )
                    
                    st.metric("🎵 Total de canciones", len(canciones_playlist))
                else:
                    st.info("Esta playlist no tiene canciones agregadas.")
    else:
        st.warning("No hay playlists disponibles en el sistema.")

def mostrar_reportes():
    """Sección de reportes y análisis"""
    st.header("📊 Reportes y Análisis")
    
    # Pestañas para diferentes tipos de reportes
    tab1, tab2, tab3, tab4 = st.tabs(["👥 Usuarios", "🎤 Artistas", "🎼 Géneros", "📈 General"])
    
    with tab1:
        st.subheader("👥 Reporte de Usuarios")
        df_usuarios = generar_reporte_usuarios()
        
        if not df_usuarios.empty:
            # Mostrar tabla de reporte
            st.dataframe(
                df_usuarios,
                column_config={
                    "nombre": "👤 Usuario",
                    "pais": "🌍 País",
                    "edad": "🎂 Edad",
                    "suscripcion_activa": "💳 Suscripción",
                    "canciones_diferentes": "🎵 Canciones Únicas",
                    "total_reproducciones": "▶️ Reproducciones",
                    "playlists_creadas": "📋 Playlists"
                },
                hide_index=True,
                use_container_width=True
            )
            
            # Gráficos de análisis
            col1, col2 = st.columns(2)
            
            with col1:
                # Distribución de suscripciones
                if 'suscripcion_activa' in df_usuarios.columns:
                    suscripciones = df_usuarios['suscripcion_activa'].value_counts()
                    fig = px.pie(
                        values=suscripciones.values, 
                        names=['Activa' if x else 'Inactiva' for x in suscripciones.index],
                        title="Estado de Suscripciones"
                    )
                    st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Top usuarios más activos
                if 'total_reproducciones' in df_usuarios.columns:
                    top_usuarios = df_usuarios.nlargest(5, 'total_reproducciones')
                    fig = px.bar(
                        top_usuarios,
                        x='nombre',
                        y='total_reproducciones',
                        title="Top 5 Usuarios Más Activos"
                    )
                    fig.update_layout(xaxis_tickangle=-45)
                    st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No hay datos de usuarios disponibles para el reporte.")
    
    with tab2:
        st.subheader("🎤 Reporte de Artistas")
        df_artistas = generar_reporte_artistas()
        
        if not df_artistas.empty:
            st.dataframe(
                df_artistas,
                column_config={
                    "nombre_artista": "🎤 Artista",
                    "pais_artista": "🌍 País",
                    "anio_debut": "📅 Debut",
                    "total_canciones": "🎵 Canciones",
                    "total_albums": "💿 Álbums",
                    "reproducciones_totales": "▶️ Reproducciones"
                },
                hide_index=True,
                use_container_width=True
            )
            
            # Top artistas más populares
            if 'reproducciones_totales' in df_artistas.columns:
                top_artistas = df_artistas.nlargest(10, 'reproducciones_totales')
                fig = px.bar(
                    top_artistas,
                    x='nombre_artista',
                    y='reproducciones_totales',
                    title="Top 10 Artistas Más Reproducidos"
                )
                fig.update_layout(xaxis_tickangle=-45)
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No hay datos de artistas disponibles para el reporte.")
    
    with tab3:
        st.subheader("🎼 Reporte por Géneros")
        df_generos = generar_reporte_generos()
        
        if not df_generos.empty:
            st.dataframe(
                df_generos,
                column_config={
                    "genero_cancion": "🎼 Género",
                    "total_canciones": "🎵 Total Canciones",
                    "reproducciones_totales": "▶️ Reproducciones",
                    "duracion_promedio_min": "⏱️ Duración Promedio (min)"
                },
                hide_index=True,
                use_container_width=True
            )
            
            # Gráfico de distribución por géneros
            fig = px.treemap(
                df_generos,
                values='total_canciones',
                names='genero_cancion',
                title="Distribución de Canciones por Género"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No hay datos de géneros disponibles para el reporte.")
    
    with tab4:
        st.subheader("📈 Estadísticas Generales")
        stats = generar_estadisticas_generales()
        
        if not stats.empty:
            # Mostrar métricas generales
            col1, col2, col3, col4, col5 = st.columns(5)
            
            with col1:
                st.metric("👥 Usuarios", stats.iloc[0]['total_usuarios'])
            with col2:
                st.metric("🎤 Artistas", stats.iloc[0]['total_artistas'])
            with col3:
                st.metric("🎵 Canciones", stats.iloc[0]['total_canciones'])
            with col4:
                st.metric("📋 Playlists", stats.iloc[0]['total_playlists'])
            with col5:
                st.metric("▶️ Reproducciones", stats.iloc[0]['total_reproducciones'])
            
            st.success("Sistema de streaming funcionando correctamente ✅")
        else:
            st.info("Estadísticas generales no disponibles.")