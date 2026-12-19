import random, subprocess

# Roz Naya Title
titles = [
    "8 Hours Chill Music & Sounds for Sleep, Study & Relax | Ideal Relaxing Sounds - Daily New Video",
    "8 Hours Lofi Cat Dancing Music for Sleep & Study | Ideal Relaxing Sounds",
    "8 Hours Cute Dancing Cat Relaxing Music | Ideal Relaxing Sounds",
    "8 Hours Dreamy Lofi Beats for Sleep & Focus | Ideal Relaxing Sounds",
]
title = random.choice(titles)
with open("title.txt","w") as f: f.write(title)
with open("description.txt","w") as f: f.write(f"""{title}

Relax, sleep, study and focus with our calming sounds. New relaxing video every day.

#relaxing #sleepmusic #studymusic #calm #relaxingsounds #lofi #dancingcat
""")

# GitHub Khud Naya Style Banayega - 1 Pic Se
hue = random.randint(-80, 80)  # Roz naya colour
brightness = random.uniform(-0.1, 0.15)  # Kabhi light, kabhi dark
saturation = random.uniform(1.1, 1.6)  # Colour gehra ya halka
flip = random.choice(["", ",hflip"])  # Kabhi pic ulta
crop_zoom = random.choice(["1.05", "1.15", "1.25"])  # Kabhi paas, kabhi door
wave_colors = random.choice([
    "#FF5DA2|#B967FF|#5DA2FF",
    "#FFD166|#FF6B6B|#FF9F43",
    "#00F5D4|#00BBF9|#9B5DE5",
    "#F15BB5|#FEE440|#00BBF9",
    "#FF8C42|#FF3E9D|#B967FF",
])
speed = random.choice(["0.06", "0.08", "0.10"])

# NAYA CHANGE - Duration har roz thori alag hogi
extra_seconds = random.randint(1, 59)
total_duration = 8 * 3600 + extra_seconds
print(f"Aaj ki video: 8 Ghante {extra_seconds} Second ki hogi")

print(f"Today Style -> Hue:{hue} Bright:{brightness:.2f} Sat:{saturation:.2f} Flip:{flip} Zoom:{crop_zoom} Wave:{wave_colors}")

cmd = [
    "ffmpeg", "-y",
    "-loop", "1", "-i", "background.jpg",
    "-stream_loop", "-1", "-i", "audio.mp3",
    "-filter_complex",
    f"[0:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,hue=h={hue}:s={saturation}:b={brightness}{flip},zoompan=z='{crop_zoom}+0.04*sin(on*{speed})':x='iw/2-(iw/zoom/2)+8*sin(on*0.05)':y='ih/2-(ih/zoom/2)+6*sin(on*{speed})':d=25000:s=1280x720:fps=30[bg];"
    f"[1:a]asplit=2[a1][a2];"
    f"[a1]showwaves=s=1280x120:mode=line:rate=30:colors={wave_colors}[wave];"
    "[bg][wave]overlay=0:600:format=yuv420[v]",
    "-map", "[v]", "-map", "[a2]",
    "-t", str(total_duration), "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "128k", "-shortest", "final_8h.mp4"
]
subprocess.run(cmd)
print("Done - Same Pic, New Style!")
