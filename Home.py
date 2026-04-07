import streamlit as st


st.set_page_config(
    page_title="Reconocimiento Facial con IA",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
        .hero {
            padding: 2rem 1.5rem;
            border-radius: 24px;
            background: linear-gradient(135deg, rgba(16,24,40,0.96), rgba(28,54,90,0.92));
            border: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 18px 60px rgba(0,0,0,0.22);
        }
        .hero h1, .hero h2, .hero p { color: #f8fafc; }
        .card {
            padding: 1rem 1.1rem;
            border-radius: 18px;
            background: rgba(255,255,255,0.06);
            border: 1px solid rgba(255,255,255,0.08);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.image("images/logo.webp", use_container_width=True)
    st.markdown("### Proyecto ML")
    st.write("Reconocimiento facial con detección de emociones, género y edad.")
    st.markdown("**Navegación**")
    st.markdown("- Inicio\n- Análisis\n- Demo / resultados")


st.markdown(
    """
    <div class="hero">
        <h1>Reconocimiento facial con detección de emociones, género y edad</h1>
        <p>Aplicación desarrollada con Streamlit y un enfoque profesional para desplegar una demo clara, explicable y lista para Streamlit Cloud.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)
col1.metric("Interfaz", "Streamlit")
col2.metric("Análisis facial", "DeepFace")
col3.metric("Video", "Navegador")

st.write("")

left, right = st.columns([1.2, 0.8])
with left:
    st.subheader("Objetivo")
    st.write(
        "Crear una aplicación que analice un rostro en tiempo real desde el navegador y muestre emociones, género y una estimación aproximada de edad."
    )
    st.subheader("Enfoque técnico")
    st.markdown(
        """
        - Interfaz: Streamlit
        - Captura de cámara: streamlit-webrtc
        - Análisis facial: DeepFace
        - Procesamiento auxiliar: NumPy, Pillow
        - Despliegue: Streamlit Cloud
        """
    )

with right:
    st.markdown(
        """
        <div class="card">
            <h3 style="margin-top:0;">Estado del proyecto</h3>
            <p style="margin-bottom:0;">Esta versión prepara la estructura base: navegación, identidad visual y dependencias mínimas para integrar el análisis facial en el siguiente paso.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.subheader("Ruta de trabajo")
phase1, phase2, phase3 = st.columns(3)
phase1.markdown("**1. Base profesional**\n\nPortada, tema visual y dependencias limpias.")
phase2.markdown("**2. Integración facial**\n\nCámara en navegador y análisis con DeepFace.")
phase3.markdown("**3. Ajuste final**\n\nOptimización, documentación y despliegue.")

st.markdown("---")
st.caption("Proyecto académico de Machine Learning para despliegue en Streamlit Cloud.")