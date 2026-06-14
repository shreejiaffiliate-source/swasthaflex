import os
from moviepy.editor import VideoFileClip

INPUT_DIR = "exercise_videos"
OUTPUT_DIR = "exercise_gifs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

created = 0
failed = 0

for root, dirs, files in os.walk(INPUT_DIR):

    for file in files:

        if not file.lower().endswith(".mp4"):
            continue

        input_path = os.path.join(root, file)

        exercise_slug = os.path.basename(root)

        output_folder = os.path.join(
            OUTPUT_DIR,
            exercise_slug,
        )

        os.makedirs(output_folder, exist_ok=True)

        output_path = os.path.join(
            output_folder,
            "preview.gif",
        )

        print(f"Creating GIF: {exercise_slug}")

        try:

            clip = VideoFileClip(input_path)

            duration = min(5, clip.duration)

            clip = clip.subclip(0, duration)

            clip = clip.resize(height=420)

            clip.write_gif(
                output_path,
                fps=12,
                program="ffmpeg",
            )

            clip.close()

            created += 1

            print(f"Created: {output_path}")

        except Exception as e:

            failed += 1

            print(f"Failed: {exercise_slug}")
            print(e)

print()
print(f"GIFs created: {created}")
print(f"Failed: {failed}")