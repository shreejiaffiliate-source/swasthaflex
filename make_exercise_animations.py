import os
from PIL import Image

# MoviePy old version Pillow ke old ANTIALIAS ko use karta hai.
# New Pillow me ANTIALIAS remove hai, isliye patch.
if not hasattr(Image, "ANTIALIAS"):
    Image.ANTIALIAS = Image.Resampling.LANCZOS

from moviepy.editor import VideoFileClip

INPUT_DIR = "exercise_videos"
OUTPUT_DIR = "exercise_animations"

os.makedirs(OUTPUT_DIR, exist_ok=True)

count = 0
success = 0

for root, dirs, files in os.walk(INPUT_DIR):
    for file in files:
        if not file.lower().endswith((".mp4", ".mov", ".mkv")):
            continue

        count += 1

        input_path = os.path.join(root, file)
        exercise_name = os.path.basename(root)

        output_folder = os.path.join(OUTPUT_DIR, exercise_name)
        os.makedirs(output_folder, exist_ok=True)

        output_path = os.path.join(
            output_folder,
            f"{exercise_name}_animation.mp4"
        )

        print(f"Creating animation: {output_path}")

        try:
            clip = VideoFileClip(input_path)

            duration = min(6, clip.duration)
            clip = clip.subclip(0, duration)

            w, h = clip.size
            min_side = min(w, h)

            x1 = (w - min_side) // 2
            y1 = (h - min_side) // 2

            clip = clip.crop(
                x1=x1,
                y1=y1,
                x2=x1 + min_side,
                y2=y1 + min_side,
            )

            clip = clip.resize((720, 720))

            clip.write_videofile(
                output_path,
                codec="libx264",
                audio=False,
                fps=24,
                verbose=False,
                logger=None,
            )

            clip.close()
            success += 1
            print(f"Done: {output_path}")

        except Exception as e:
            print(f"Error in {exercise_name}: {e}")

print(f"Videos found: {count}")
print(f"Animations created: {success}")