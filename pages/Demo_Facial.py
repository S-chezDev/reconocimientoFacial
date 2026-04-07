import streamlit as st

try:
    import av
    import cv2
    import numpy as np
    from deepface import DeepFace
    from streamlit_webrtc import VideoProcessorBase, WebRtcMode, webrtc_streamer
except ImportError as error:
    st.title("Demo y despliegue")
    st.error(
        "Faltan dependencias para ejecutar la demo facial. Verifica que `streamlit-webrtc`, `deepface`, `av` y `opencv-python-headless` estén instalados."
    )
    st.exception(error)
    st.stop()


st.title("Demo en vivo")
st.write(
    "Abre la cámara desde el navegador para probar detección de emoción, género y edad aproximada en tiempo real."
)


class FaceAnalysisProcessor(VideoProcessorBase):
    def __init__(self):
        self.frame_count = 0
        self.last_result = None
        self.last_error = None

    def _analyze_frame(self, image_bgr):
        try:
            result = DeepFace.analyze(
                img_path=image_bgr,
                actions=["emotion", "age", "gender"],
                enforce_detection=False,
                silent=True,
            )
            if isinstance(result, list):
                result = result[0] if result else None
            self.last_result = result
            self.last_error = None
        except Exception as error:
            self.last_error = str(error)

    def recv(self, frame):
        image_bgr = frame.to_ndarray(format="bgr24")
        self.frame_count += 1

        if self.frame_count % 8 == 0:
            self._analyze_frame(image_bgr)

        annotated = image_bgr.copy()

        if self.last_result:
            region = self.last_result.get("region") or {}
            x = int(region.get("x", 20))
            y = int(region.get("y", 20))
            w = int(region.get("w", 0))
            h = int(region.get("h", 0))

            if w > 0 and h > 0:
                cv2.rectangle(annotated, (x, y), (x + w, y + h), (34, 197, 94), 2)

            emotion = str(self.last_result.get("dominant_emotion", "Desconocida"))
            gender = str(self.last_result.get("dominant_gender", "Desconocido"))
            age = int(self.last_result.get("age", 0) or 0)
            label = f"{emotion} | {gender} | {age} años"

            cv2.rectangle(annotated, (x, max(0, y - 35)), (x + 360, y), (17, 24, 39), -1)
            cv2.putText(
                annotated,
                label,
                (x + 8, max(20, y - 12)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (248, 250, 252),
                2,
                cv2.LINE_AA,
            )
        else:
            cv2.putText(
                annotated,
                "Buscando rostro...",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (34, 197, 94),
                2,
                cv2.LINE_AA,
            )

        return av.VideoFrame.from_ndarray(annotated, format="bgr24")


left, right = st.columns([1.25, 0.75])
with left:
    st.subheader("Activar cámara")
    ctx = webrtc_streamer(
        key="face-analysis",
        mode=WebRtcMode.SENDRECV,
        media_stream_constraints={"video": True, "audio": False},
        video_processor_factory=FaceAnalysisProcessor,
        async_processing=True,
        rtc_configuration={"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]},
    )

with right:
    st.subheader("Resultado esperado")
    st.markdown(
        """
        - El video aparece en esta misma página.
        - Si hay un rostro visible, el sistema marca un recuadro y etiqueta la predicción.
        - El análisis se ejecuta por intervalos para mantener el rendimiento.
        """
    )

    if ctx.video_processor and getattr(ctx.video_processor, "last_result", None):
        result = ctx.video_processor.last_result
        emotion = result.get("dominant_emotion", "N/A")
        gender = result.get("dominant_gender", "N/A")
        age = result.get("age", "N/A")

        st.metric("Emoción", emotion)
        st.metric("Género", gender)
        st.metric("Edad estimada", age)
    else:
        st.info("Activa la cámara y coloca tu rostro frente al dispositivo para ver las predicciones.")

    if ctx.video_processor and getattr(ctx.video_processor, "last_error", None):
        st.warning(ctx.video_processor.last_error)

st.caption("Si el navegador pide permiso, autoriza el acceso a la cámara para realizar la prueba.")