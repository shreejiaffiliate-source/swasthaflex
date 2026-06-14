import os
from PIL import Image

FOLDERS = [
    "category_assets",
    "exercise_thumbnails",
    "program_assets",
]

fixed = 0
failed = 0

for folder in FOLDERS:

    if not os.path.exists(folder):
        print(f"Folder not found: {folder}")
        continue

    for root, dirs, files in os.walk(folder):

        for file in files:

            if not file.lower().endswith((
                ".jpg",
                ".jpeg",
                ".png",
                ".webp",
            )):
                continue

            path = os.path.join(root, file)

            try:
                image = Image.open(path).convert("RGB")

                image.save(
                    path,
                    "JPEG",
                    quality=90,
                )

                fixed += 1
                print(f"Fixed: {path}")

            except Exception as e:
                failed += 1
                print(f"Failed: {path}")
                print(e)

print()
print(f"Fixed images: {fixed}")
print(f"Failed images: {failed}")