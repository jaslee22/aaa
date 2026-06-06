import asyncio, ssl
import edge_tts
from edge_tts import communicate as _c

# Use the system CA bundle (proxy's cert is trusted there) instead of certifi
_c._SSL_CTX = ssl.create_default_context(cafile="/etc/ssl/certs/ca-certificates.crt")

VOICE = "ko-KR-SunHiNeural"   # 차분한 여성 음성
RATE = "-8%"                   # 또렷하게 약간 느리게

with open("verses_script.txt", encoding="utf-8") as f:
    text = f.read().strip()

async def main():
    comm = edge_tts.Communicate(text, VOICE, rate=RATE)
    await comm.save("verses.mp3")
    print("saved verses.mp3")

asyncio.run(main())
