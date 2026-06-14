import os
import requests
from PIL import Image
from io import BytesIO

PEXELS_API_KEY = "DhateqU9Tbkf42kaTIbjXi8k5VvV2QQGp7RYWlNbGcX79ghaEuH072Rq"

EXERCISES = [
    "neck stretch exercise",
    "shoulder roll exercise",
    "side neck bend stretch",
    "cat cow stretch",
    "cobra stretch",
    "child pose yoga",
    "hamstring stretch",
    "quad stretch",
    "butterfly pose yoga",
    "seated twist stretch",
    "forward fold stretch",
    "hip opener stretch",
    "arm circle exercise",
    "shoulder stretch exercise",
    "upper trap stretch",
    "knee to chest stretch",
    "glute bridge exercise",
    "standing side stretch",
    "side bend stretch",
    "deep breathing yoga",
    "wrist stretch",
    "ankle rotation exercise",
    "calf stretch",
    "wall chest stretch",
    "spine rotation stretch",
    "pelvic tilt exercise",
    "bird dog exercise",
    "downward dog yoga",
    "happy baby pose yoga",
    "wall shoulder opener",
    "neck rotation stretch",
    "dynamic leg swing",
    "side lunge stretch",
    "thoracic twist stretch",
]

BASE_DIR = "exercise_thumbnails"
os.makedirs(BASE_DIR, exist_ok=True)

headers = {"Authorization": PEXELS_API_KEY}


def safe_name(text):
    return text.lower().replace(" ", "_").replace("-", "_")


def crop_to_16_9(image):
    width, height = image.size
    target_ratio = 16 / 9
    current_ratio = width / height

    if current_ratio > target_ratio:
        new_width = int(height * target_ratio)
        left = (width - new_width) // 2
        image = image.crop((left, 0, left + new_width, height))
    else:
        new_height = int(width / target_ratio)
        top = (height - new_height) // 2
        image = image.crop((0, top, width, top + new_height))

    return image.resize((1280, 720))


for exercise in EXERCISES:

    folder_name = safe_name(exercise)
    folder_path = os.path.join(BASE_DIR, folder_name)

    os.makedirs(folder_path, exist_ok=True)

    print(f"Searching thumbnails: {exercise}")

    response = requests.get(
        "https://api.pexels.com/v1/search",
        headers=headers,
        params={
            "query": exercise,
            "per_page": 3,
            "orientation": "landscape",
        },
        timeout=20,
    )

    if response.status_code != 200:
        print(f"Failed search: {exercise} -> {response.text}")
        continue

    photos = response.json().get("photos", [])

    if not photos:
        print(f"No image found: {exercise}")
        continue

    for index, photo in enumerate(photos, start=1):

        image_url = photo["src"]["large"]

        try:
            image_response = requests.get(
                image_url,
                timeout=30
            )

            image = Image.open(
                BytesIO(image_response.content)
            ).convert("RGB")

            image = crop_to_16_9(image)

            file_path = os.path.join(
                folder_path,
                f"{folder_name}_{index}.jpg"
            )

            image.save(
                file_path,
                "JPEG",
                quality=85
            )

            print(f"Downloaded: {file_path}")

        except Exception as e:
            print(f"Image error: {exercise} -> {e}")

print("All thumbnails downloaded.")