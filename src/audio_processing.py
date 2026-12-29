import os
import csv
from faster_whisper import WhisperModel

# Load Whisper model
model = WhisperModel("small", device="cpu", compute_type="int8")

audio_folder = "audio"
output_folder = "outputs/transcripts"

os.makedirs(output_folder, exist_ok=True)

all_transcripts = []

for i in range(1, 6):
    audio_file = f"audio{i}.mpeg"
    audio_path = os.path.join(audio_folder, audio_file)

    print(f"\nProcessing {audio_file}...")

    segments, info = model.transcribe(
        audio_path,
        language="ar"
    )

    transcript = []

    for segment in segments:
        transcript.append(segment.text)

    full_text = " ".join(transcript)

    text_file = os.path.join(
        output_folder,
        f"audio{i}_transcript.txt"
    )

    with open(text_file, "w", encoding="utf-8") as file:
        file.write(full_text)

    all_transcripts.append({
        "audio": audio_file,
        "language": info.language,
        "duration": info.duration,
        "transcript": full_text
    })

    print(f"Audio {i} completed!")

# Save all transcripts in one CSV file
with open(
    "outputs/transcripts.csv",
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["audio", "language", "duration", "transcript"]
    )

    writer.writeheader()
    writer.writerows(all_transcripts)

print("\nAll audio files transcribed successfully!")