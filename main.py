# Writes the AI Shorts formula entry.
import os

ENTRY = "0-2s:06:00 alarm,wallet↑'I slept 8h,AI didn't—03:30 near-broke it'(loop).Word-by-word InterBlack68@64%,wht;yellow=#,red=risk,green=$.2-14:02/03:30/05,14-18 rehook faucet died,18-24 log,24-27 fix,27-30 bal+loop.9:16→5svid,ElevenLabs45/75/1.08,Whisper,CapCut.Lock3;swap task/fail."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
