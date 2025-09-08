import whisper

def transcribe_audio(audio_path):
    model = whisper.load_model("tiny")  # lightweight model
    result = model.transcribe(audio_path)
    segments = result.get("segments", [])
    transcript = "\n".join([f"[{seg['start']:.2f} - {seg['end']:.2f}] {seg['text']}" for seg in segments])
    return transcript, segments
