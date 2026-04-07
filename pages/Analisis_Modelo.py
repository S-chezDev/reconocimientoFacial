import streamlit as st


st.title("Análisis del modelo")
st.write(
    "Esta página resume la decisión técnica del proyecto: usar una interfaz web ligera y un modelo facial preentrenado para obtener resultados explicables y rápidos de desplegar."
)

tab1, tab2, tab3 = st.tabs(["Librerías", "Modelo", "Criterios"])

with tab1:
    st.subheader("Librerías seleccionadas")
    st.markdown(
        """
        - **Streamlit**: interfaz web y multipágina.
        - **streamlit-webrtc**: captura de cámara desde el navegador.
        - **DeepFace**: detección de emoción, género y edad.
        - **NumPy**: manejo de arrays y frames.
        - **Pillow**: manipulación de imágenes.
        - **TensorFlow CPU**: backend compatible para DeepFace en despliegue.
        - **OpenCV headless**: soporte interno para procesamiento de imagen sin interfaz gráfica.
        """
    )

with tab2:
    st.subheader("Modelo de Machine Learning")
    st.write(
        "DeepFace agrupa modelos preentrenados para análisis facial. Para este proyecto conviene porque evita entrenar desde cero, reduce el tiempo de desarrollo y permite justificar claramente cómo se obtiene cada predicción."
    )
    st.markdown(
        """
        **Qué hace el modelo**
        - Detecta un rostro dentro del video.
        - Analiza rasgos faciales relevantes.
        - Devuelve emoción, género y edad estimada.

        **Por qué usarlo**
        - Es más rápido de implementar.
        - Tiene una explicación conceptual clara para el video.
        - Funciona bien para una demo académica.
        """
    )

with tab3:
    st.subheader("Criterios de calidad")
    st.markdown(
        """
        - Importar solo lo necesario en cada archivo.
        - Cargar modelos una sola vez con caché.
        - Mostrar resultados claros y legibles.
        - Mantener compatibilidad con Streamlit Cloud.
        - Evitar dependencias gráficas innecesarias.
        """
    )

st.markdown("---")
st.caption("Esta página quedará lista para enlazar con la demo en vivo en el siguiente paso.")