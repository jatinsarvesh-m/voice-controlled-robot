import io
def transcribe_audio(audio_bytes):
    try:
        import speech_recognition as sr
    except ImportError as exc:
        raise RuntimeError("Install SpeechRecognition to enable microphone transcription.") from exc
    recognizer = sr.Recognizer()
    with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
        recording = recognizer.record(source)
    try:
        return recognizer.recognize_google(recording)
    except sr.UnknownValueError as exc:
        raise RuntimeError("Speech could not be understood.") from exc
    except sr.RequestError as exc:
        raise RuntimeError("Online speech recognition service is unavailable.") from exc
