import streamlit as st
import cv2
from deepface import DeepFace
import pandas as pd

st.set_page_config(page_title="AI Emotion Analytics", layout="wide")
st.title("📊 Real-Time Emotion Analytics")

col1, col2 = st.columns([2,1])

video_placeholder = col1.empty()
chart_placeholder = col2.empty()

run = st.checkbox("Start Analytics System")

if run:

    cap = cv2.VideoCapture(0)

    while cap.isOpened():

        ret, frame = cap.read()
        if not ret:
            break

        try:

            results = DeepFace.analyze(
                frame,
                actions=['emotion'],
                enforce_detection=False
            )

            emotions = results[0]['emotion']
            dominant = results[0]['dominant_emotion']

            region = results[0]['region']
            x,y,w,h = region['x'],region['y'],region['w'],region['h']

            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
            cv2.putText(frame,dominant,(x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.9,(0,255,0),2)

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            video_placeholder.image(frame_rgb)

            emotion_df = pd.DataFrame(
                emotions.items(),
                columns=["Emotion","Confidence"]
            )

            chart_placeholder.bar_chart(
                emotion_df.set_index("Emotion")
            )

        except Exception as e:
            st.error(e)
            break

    cap.release()

else:
    st.info("System Offline. Check the box to begin.")