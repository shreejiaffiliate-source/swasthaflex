import os
import requests
from PIL import Image
from io import BytesIO

PEXELS_API_KEY = "DhateqU9Tbkf42kaTIbjXi8k5VvV2QQGp7RYWlNbGcX79ghaEuH072Rq"

CATEGORIES = [
    ("Full Body Stretch", "full-body-stretch", "full body stretching fitness"),
    ("Neck & Shoulder Relief", "neck-shoulder-relief", "neck shoulder stretch exercise"),
    ("Back Relief", "back-relief", "back pain stretching exercise"),
    ("Office Stretch", "office-stretch", "office desk stretching"),
    ("Lower Body Stretch", "lower-body-stretch", "leg stretching fitness"),
    ("Yoga Mobility", "yoga-mobility", "yoga mobility stretching"),
    ("Morning Stretch", "morning-stretch", "morning stretching yoga"),
    ("Bedtime Relaxation", "bedtime-relaxation", "relaxing yoga stretch"),
    ("Posture Correction", "posture-correction", "posture correction exercise"),
    ("Spine Mobility", "spine-mobility", "spine mobility stretch"),
    ("Hip Flexibility", "hip-flexibility", "hip flexibility yoga"),
    ("Leg Flexibility", "leg-flexibility", "leg flexibility stretch"),
    ("Beginner Mobility", "beginner-mobility", "beginner mobility exercise"),
    ("Intermediate Mobility", "intermediate-mobility", "mobility workout stretch"),
    ("Advanced Flexibility", "advanced-flexibility", "advanced flexibility yoga"),
    ("Quick 5 Min Stretch", "quick-5-min-stretch", "quick stretching routine"),
    ("Stress Relief Stretch", "stress-relief-stretch", "stress relief yoga"),
    ("Daily Stretch Routine", "daily-stretch-routine", "daily stretching exercise"),
    ("Full Recovery Flow", "full-recovery-flow", "recovery stretching fitness"),
    ("Core Mobility", "core-mobility", "core mobility exercise"),
    ("Knee Pain Relief", "knee-pain-relief", "knee pain stretching"),
    ("Wrist & Arm Mobility", "wrist-arm-mobility", "wrist arm stretch"),
    ("Ankle Mobility", "ankle-mobility", "ankle mobility exercise"),
    ("Mobility for Seniors", "mobility-for-seniors", "senior stretching exercise"),
    ("Athlete Recovery", "athlete-recovery", "athlete recovery stretch"),
    ("Flexibility Challenge", "flexibility-challenge", "flexibility challenge yoga"),
]

BASE_DIR = "category_assets"
os.makedirs(BASE_DIR, exist_ok=True)

headers = {"Authorization": PEXELS_API_KEY}


def crop_to_ratio(image, ratio, size):
    width, height = image.size
    current_ratio = width / height

    if current_ratio > ratio:
        new_width = int(height * ratio)
        left = (width - new_width) // 2
        image = image.crop((left, 0, left + new_width, height))
    else:
        new_height = int(width / ratio)
        top = (height - new_height) // 2
        image = image.crop((0, top, width, top + new_height))

    return image.resize(size)


for name, slug, query in CATEGORIES:
    folder_path = os.path.join(BASE_DIR, slug)
    os.makedirs(folder_path, exist_ok=True)

    cover_path = os.path.join(folder_path, "cover.jpg")
    icon_path = os.path.join(folder_path, "icon.jpg")

    if os.path.exists(cover_path) and os.path.exists(icon_path):
        print(f"Already exists: {slug}")
        continue

    print(f"Downloading category assets: {name}")

    response = requests.get(
        "https://api.pexels.com/v1/search",
        headers=headers,
        params={
            "query": query,
            "per_page": 1,
            "orientation": "landscape",
        },
        timeout=20,
    )

    if response.status_code != 200:
        print(f"Failed: {name} -> {response.text}")
        continue

    photos = response.json().get("photos", [])
    if not photos:
        print(f"No image found: {name}")
        continue

    image_url = photos[0]["src"]["large"]

    try:
        image_response = requests.get(image_url, timeout=30)
        image = Image.open(BytesIO(image_response.content)).convert("RGB")

        cover = crop_to_ratio(image, 16 / 9, (1280, 720))
        cover.save(cover_path, "JPEG", quality=88)

        icon = crop_to_ratio(image, 1, (512, 512))
        icon.save(icon_path, "JPEG", quality=90)

        print(f"Saved: {cover_path}")
        print(f"Saved: {icon_path}")

    except Exception as e:
        print(f"Image error {name}: {e}")

print("All category assets downloaded.")