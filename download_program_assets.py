import os
import requests
from PIL import Image
from io import BytesIO

PEXELS_API_KEY = "DhateqU9Tbkf42kaTIbjXi8k5VvV2QQGp7RYWlNbGcX79ghaEuH072Rq"

PROGRAMS = [
    ("15 Min Full Body Stretch", "15-min-full-body-stretch", "full body stretching fitness"),
    ("5 Min Office Stretch", "5-min-office-stretch", "office desk stretching"),
    ("8 Min Neck Relief", "8-min-neck-relief", "neck shoulder stretch exercise"),
    ("7 Min Back Relief", "7-min-back-relief", "back pain stretching exercise"),
    ("12 Min Lower Body Stretch", "12-min-lower-body-stretch", "leg stretching fitness"),
    ("10 Min Yoga Mobility", "10-min-yoga-mobility", "yoga mobility stretching"),
    ("Morning Energy Flow", "morning-energy-flow", "morning stretching yoga"),
    ("Bedtime Relaxation Stretch", "bedtime-relaxation-stretch", "relaxing yoga stretch"),
    ("Posture Fix Routine", "posture-fix-routine", "posture correction exercise"),
    ("Spine Recovery Flow", "spine-recovery-flow", "spine mobility stretch"),
    ("Hip Mobility Routine", "hip-mobility-routine", "hip flexibility yoga"),
    ("Full Recovery Session", "full-recovery-session", "recovery stretching fitness"),
    ("Quick Daily Stretch", "quick-daily-stretch", "quick stretching routine"),
    ("Stress Relief Flow", "stress-relief-flow", "stress relief yoga"),
    ("Beginner Mobility Flow", "beginner-mobility-flow", "beginner mobility exercise"),
    ("Intermediate Mobility Flow", "intermediate-mobility-flow", "mobility workout stretch"),
    ("Advanced Flexibility Routine", "advanced-flexibility-routine", "advanced flexibility yoga"),
    ("Knee Recovery Routine", "knee-recovery-routine", "knee pain stretching"),
    ("Core Mobility Flow", "core-mobility-flow", "core mobility exercise"),
    ("Athlete Recovery Session", "athlete-recovery-session", "athlete recovery stretch"),
]

BASE_DIR = "program_assets"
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


for title, slug, query in PROGRAMS:
    folder_path = os.path.join(BASE_DIR, slug)
    os.makedirs(folder_path, exist_ok=True)

    cover_path = os.path.join(folder_path, "cover.jpg")
    banner_path = os.path.join(folder_path, "banner.jpg")

    if os.path.exists(cover_path) and os.path.exists(banner_path):
        print(f"Already exists: {slug}")
        continue

    print(f"Downloading assets: {title}")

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
        print(f"Failed: {title} -> {response.text}")
        continue

    photos = response.json().get("photos", [])
    if not photos:
        print(f"No image found: {title}")
        continue

    image_url = photos[0]["src"]["large"]

    try:
        image_response = requests.get(image_url, timeout=30)
        image = Image.open(BytesIO(image_response.content)).convert("RGB")

        cover = crop_to_ratio(image, 16 / 9, (1280, 720))
        cover.save(cover_path, "JPEG", quality=88)

        banner = crop_to_ratio(image, 21 / 9, (1920, 820))
        banner.save(banner_path, "JPEG", quality=88)

        print(f"Saved: {cover_path}")
        print(f"Saved: {banner_path}")

    except Exception as e:
        print(f"Image error {title}: {e}")

print("All program assets downloaded.")