import streamlit as st

st.title("🏠 Bienvenido a la Aplicación")
st.write("Esta es la página de **Inicio**.")

st.markdown("""
Aquí puedes encontrar:
- Una breve descripción de la aplicación.
- Instrucciones sobre cómo navegar en el menú lateral.
- Accesos rápidos a las secciones principales.
""")

st.info("Usa el menú lateral para moverte entre Inicio, Análisis y Configuración.")

st.image("https://static.streamlit.io/examples/cat.jpg", caption="Ejemplo de imagen en Inicio")
