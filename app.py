
import streamlit as st
from PIL import Image
import numpy as np

st.set_page_config(
    page_title="XRay 3D Lab",
    page_icon="🦴",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #101923;
}
h1, h2, h3 {
    color: #43C6D9;
}
</style>
""", unsafe_allow_html=True)

st.title("🦴 XRay 3D Lab")
st.subheader("Laboratorio de reconstrucción anatómica tridimensional")

st.markdown("""
**Plataforma experimental de investigación**

Procesamiento de radiografías, análisis anatómico
y desarrollo de reconstrucciones tridimensionales mediante IA.
""")

st.divider()

st.header("1. Carga de estudios radiográficos")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Radiografía frontal")
    frontal = st.file_uploader(
        "Seleccionar imagen frontal",
        type=["png", "jpg", "jpeg"],
        key="frontal"
    )

    if frontal:
        image = Image.open(frontal).convert("L")
        st.image(image, caption="Proyección frontal",
                 use_container_width=True)

        st.success("Imagen frontal cargada")
        st.write("Resolución:", image.size)

with col2:
    st.subheader("Radiografía lateral")
    lateral = st.file_uploader(
        "Seleccionar imagen lateral",
        type=["png", "jpg", "jpeg"],
        key="lateral"
    )

    if lateral:
        image = Image.open(lateral).convert("L")
        st.image(image, caption="Proyección lateral",
                 use_container_width=True)

        st.success("Imagen lateral cargada")
        st.write("Resolución:", image.size)

st.divider()

st.header("2. Estado del laboratorio")

if frontal and lateral:
    st.success("Estudio completo: dos proyecciones disponibles")
elif frontal or lateral:
    st.warning("Estudio incompleto: falta una proyección")
else:
    st.info("Esperando la carga de imágenes radiográficas")

st.divider()

st.header("3. Reconstrucción tridimensional")

st.info("""
Módulo en desarrollo.

Próximas funciones:
- Segmentación anatómica.
- Correspondencia entre proyecciones.
- Estimación de profundidad.
- Reconstrucción volumétrica.
- Visualización 3D interactiva.
- Comparación con TAC de referencia.
""")

st.caption(
    "XRay 3D Lab | Investigación experimental | "
    "No destinado al diagnóstico clínico."
)
