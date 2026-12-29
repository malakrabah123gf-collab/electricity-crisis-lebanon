import os
import subprocess

audio_folder = "audio"
output_folder = "outputs/audio_converted"

os.makedirs(output_folder, exist_ok=True)

ffmpeg_path = os.path.join(
    os.environ["LOCALAPPDATA"],
    "Microsoft",
    "WinGet",
    "Packages",
    "Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe",
    "ffmpeg-9.1-full_build",
    "bin",
    "ffmpeg.exe"
)

for i in range(1, 6):
    input_file = os.path.join(audio_folder, f"audio{i}.mpeg")
    output_file = os.path.join(output_folder, f"audio{i}.wav")

    print(f"Converting audio{i}...")

    subprocess.run([
        ffmpeg_path,
        "-y",
        "-i", input_file,
        "-ar", "16000",
        "-ac", "1",
        output_file
    ], check=True)

    print(f"Audio {i} converted successfully!")

print("\nAll audio files converted!")