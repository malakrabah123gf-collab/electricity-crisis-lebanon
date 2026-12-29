import os
import csv
import subprocess

audio_folder = "outputs/audio_converted"
output_file = "outputs/audio_metadata.csv"

ffprobe_path = os.path.join(
    os.environ["LOCALAPPDATA"],
    "Microsoft",
    "WinGet",
    "Packages",
    "Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe",
    "ffmpeg-9.1-full_build",
    "bin",
    "ffprobe.exe"
)

# Read transcript information
with open("outputs/transcripts.csv", "r", encoding="utf-8-sig") as file:
    transcripts = list(csv.DictReader(file))

metadata = []

for i in range(1, 6):
    filename = f"audio{i}.wav"
    filepath = os.path.join(audio_folder, filename)

    result = subprocess.run(
        [
            ffprobe_path,
            "-v", "error",
            "-show_entries", "format=duration",
            "-show_entries", "stream=sample_rate,channels",
            "-of", "default=noprint_wrappers=1",
            filepath
        ],
        capture_output=True,
        text=True,
        check=True
    )

    info = {}

    for line in result.stdout.splitlines():
        key, value = line.split("=")
        info[key] = value

    transcript_info = transcripts[i - 1]

    metadata.append({
        "audio": filename,
        "duration_seconds": round(float(info["duration"]), 2)
            if "duration" in info else "",
        "sample_rate": info.get("sample_rate", ""),
        "channels": info.get("channels", ""),
        "language": transcript_info["language"],
        "transcript_characters": len(transcript_info["transcript"]),
        "file_size_MB": round(os.path.getsize(filepath) / (1024 * 1024), 2)
    })

with open(output_file, "w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=metadata[0].keys())
    writer.writeheader()
    writer.writerows(metadata)

print("Audio metadata saved successfully!")