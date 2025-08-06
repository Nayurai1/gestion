import streamlit as st
import sys
import os

# Agregar las carpetas al path para importar módulos
sys.path.append(os.path.join(os.path.dirname(__file__), 'datos'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'logica'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'vistas'))

from auth import mostrar_login, verificar_sesion
from vistas.vistas_salidas import mostrar_dashboard

def main():
    st.set_page_config(
        page_title="StreamLit - Música Sin Límites",
        page_icon="🎵",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Header principal
    st.title("🎵 StreamLit - Música Sin Límites")
    st.markdown("Tu plataforma de streaming musical")
    st.markdown("---")
    
    # Verificar si el usuario está logueado
    if not verificar_sesion():
        mostrar_login()
    else:
        mostrar_dashboard()

if __name__ == "__main__":
    main()