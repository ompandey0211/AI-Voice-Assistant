import speech_recognition as sr


def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Listening...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=10
        )

    try:
        print("🧠 Understanding...")

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        print("You:", text)
        return text

    except sr.UnknownValueError:
        print("❌ Could not understand")
        return ""

    except sr.RequestError:
        print("❌ Speech service unavailable")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""
