import pandas as pd
import streamlit as st

# Configuración de la página
NOMBRE = "Juan José"
st.set_page_config(page_title=f"Hola mundo de {NOMBRE}", page_icon="👋")
st.title(f"Hola mundo de {NOMBRE}")

# 1. Saludo personalizado
st.header("1. Saludo")
visitante = st.text_input("¿Cómo te llamas?")
if visitante:
    st.success(f"¡Hola, {visitante}! Gracias por visitar mi app.")

# 2. Gráfica de barras controlada por un deslizador
st.header("2. Gráfica de barras")
multiplicador = st.slider("Mueve el deslizador", min_value=1, max_value=10, value=3)
datos = pd.DataFrame(
    {"Ventas": [4, 7, 2, 5, 6]},
    index=["Lun", "Mar", "Mié", "Jue", "Vie"],
)
st.bar_chart(datos * multiplicador, sort=False)  # respeta el orden Lun→Vie

# 3. Mapa con mi lugar favorito
st.header("3. Mi lugar favorito")
LUGAR = "Cerro de la Silla, Monterrey"
st.write(f"📍 {LUGAR}")
punto = pd.DataFrame({"lat": [25.6320], "lon": [-100.2370]})
st.map(punto, zoom=11)

# 4. Datos curiosos de Yucatán
st.header("4. Datos curiosos de Yucatán")
DATOS_YUCATAN = [
    ("☄️", "En la costa norte, bajo Chicxulub, está el cráter del asteroide que hace "
           "unos 66 millones de años contribuyó a la extinción de los dinosaurios."),
    ("🏛️", "Chichén Itzá es Patrimonio de la Humanidad de la UNESCO desde 1988 y en "
           "2007 fue elegida una de las Nuevas Siete Maravillas del Mundo."),
    ("💧", "Yucatán casi no tiene ríos en la superficie: el agua corre bajo tierra y "
           "aflora en miles de cenotes, que los mayas consideraban sagrados."),
]
for icono, dato in DATOS_YUCATAN:
    st.info(dato, icon=icono)

# 5. Botón de globos
st.header("5. ¡A celebrar!")
if st.button("Lanzar globos 🎈"):
    st.balloons()
