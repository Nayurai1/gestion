import streamlit as st
import hashlib

def hash_password(password):
    """Encriptar contraseña"""
    return hashlib.sha256(password.encode()).hexdigest()

def verificar_sesion():
    """Verificar si el usuario está logueado"""
    return 'usuario_logueado' in st.session_state and st.session_state.usuario_logueado

def mostrar_login():
    """Mostrar formulario de login"""
    st.header("🔐 Iniciar Sesión")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        with st.form("login_form"):
            email = st.text_input("📧 Correo electrónico")
            password = st.text_input("🔒 Contraseña", type="password")
            login_btn = st.form_submit_button("🎵 Entrar a StreamLit")
            
            if login_btn:
                if autenticar_usuario(email, password):
                    st.session_state.usuario_logueado = True
                    st.session_state.usuario_email = email
                    st.success("¡Bienvenido a StreamLit!")
                    st.rerun()
                else:
                    st.error("Credenciales incorrectas")
        
        st.markdown("---")
        st.info("**Usuario demo:** carlos1@mail.com | **Contraseña:** demo123")

def autenticar_usuario(email, password):
    """Verificar credenciales de usuario"""
    # Usuarios demo para pruebas
    usuarios_demo = {
        'carlos1@mail.com': 'demo123',
        'ana2@mail.com': 'demo123',
        'luis3@mail.com': 'demo123',
        'admin@streamlit.com': 'admin123'
    }
    return email in usuarios_demo and usuarios_demo[email] == password

def cerrar_sesion():
    """Cerrar sesión del usuario"""
    if 'usuario_logueado' in st.session_state:
        del st.session_state.usuario_logueado
    if 'usuario_email' in st.session_state:
        del st.session_state.usuario_email