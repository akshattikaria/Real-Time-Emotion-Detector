# Real-Time Emotion Detector

A Streamlit app that reads your webcam, guesses the emotion on your face with DeepFace, and charts how confident it is in each one.

## Run it

You need Python 3.11 and a webcam.

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Open http://localhost:8501 and tick **Start Analytics System**. DeepFace downloads its model the first time.

## Limits

The result is a guess from one video frame. It can be wrong, and a facial expression is not proof of how someone feels.
