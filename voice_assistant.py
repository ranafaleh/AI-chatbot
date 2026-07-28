from RealtimeSTT import AudioToTextRecorder
from RealtimeTTS import TextToAudioStream, SystemEngine
import cohere

co = cohere.ClientV2(api_key="cohere_VVZGUS7ggpYMIVnJXck6pTtH0oKKV3jHx5IkJndJ3p7m9g")
engine = SystemEngine()
stream = TextToAudioStream(engine)

def process_text(text):
    if not text.strip():
        return

    print("You said:", text)

    try:
        response = co.chat(
            model="command-r7b-12-2024",
            max_tokens=40,
            messages=[
                {"role": "user", "content": text}
            ]
        )
        reply = response.message.content[0].text
    except Exception as e:
        print("Error getting AI response:", e)
        return

    print("AI:", reply)

    recorder.stop()
    stream.feed(reply)
    stream.play()
    recorder.start()

if __name__ == '__main__':
    recorder = AudioToTextRecorder()
    while True:
        recorder.text(process_text)
