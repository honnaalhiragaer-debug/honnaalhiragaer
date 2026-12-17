import asyncio
import edge_tts
from moviepy.editor import ColorClip, AudioFileClip

VOICE = "ar-EG-SalmaNeural"
SCRIPT = "هن الحرائر.. قصة إرادة وعزيمة تصنع المستقبل، وتترك أثرًا لا يُمحى في ذاكرة التاريخ."

async def create_voice():
    communicate = edge_tts.Communicate(SCRIPT, VOICE)
    await communicate.save("voice.mp3")

def build_documentary():
    asyncio.run(create_voice())
    voice = AudioFileClip("voice.mp3")
    video = ColorClip(size=(1280, 720), color=(18, 28, 48), duration=voice.duration)
    video = video.set_audio(voice)
    video.write_videofile("honnaalhiragaer_doc.mp4", fps=24)

if __name__ == "__main__":
    build_documentary()
