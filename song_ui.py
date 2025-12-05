import gradio as gr
import pickle

# Load trained model
with open("song_model.pkl", "rb") as f:
    model = pickle.load(f)

# Prediction function
def predict(danceability, energy, loudness, speechiness, acousticness,
            instrumentalness, liveness, valence, tempo, duration_ms):
    
    features = [[danceability, energy, loudness, speechiness, acousticness,
                 instrumentalness, liveness, valence, tempo, duration_ms]]
    
    prediction = model.predict(features)[0]
    result = "🎵 Hit Song!" if prediction == 1 else "❌ Not a Hit Song"
    
    return result

# Build Gradio interface
iface = gr.Interface(
    fn=predict,
    inputs=[
        gr.Number(label="Danceability"),
        gr.Number(label="Energy"),
        gr.Number(label="Loudness"),
        gr.Number(label="Speechiness"),
        gr.Number(label="Acousticness"),
        gr.Number(label="Instrumentalness"),
        gr.Number(label="Liveness"),
        gr.Number(label="Valence"),
        gr.Number(label="Tempo"),
        gr.Number(label="Duration (ms)")
    ],
    outputs=gr.Textbox(label="Prediction"),
    title="🎶 Song Hit Prediction App",
    description="Enter song features to predict whether it's likely a Hit or Non-Hit"
)

iface.launch()
