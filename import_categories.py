import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "swastha.settings")
django.setup()

from django.core.files import File
from content.models import Category

BASE_DIR = "category_assets"

CATEGORIES = [
    ("Full Body Stretch", "full-body-stretch"),
    ("Neck & Shoulder Relief", "neck-shoulder-relief"),
    ("Back Relief", "back-relief"),
    ("Office Stretch", "office-stretch"),
    ("Lower Body Stretch", "lower-body-stretch"),
    ("Yoga Mobility", "yoga-mobility"),
    ("Morning Stretch", "morning-stretch"),
    ("Bedtime Relaxation", "bedtime-relaxation"),
    ("Posture Correction", "posture-correction"),
    ("Spine Mobility", "spine-mobility"),
    ("Hip Flexibility", "hip-flexibility"),
    ("Leg Flexibility", "leg-flexibility"),
    ("Beginner Mobility", "beginner-mobility"),
    ("Intermediate Mobility", "intermediate-mobility"),
    ("Advanced Flexibility", "advanced-flexibility"),
    ("Quick 5 Min Stretch", "quick-5-min-stretch"),
    ("Stress Relief Stretch", "stress-relief-stretch"),
    ("Daily Stretch Routine", "daily-stretch-routine"),
    ("Full Recovery Flow", "full-recovery-flow"),
    ("Core Mobility", "core-mobility"),
    ("Knee Pain Relief", "knee-pain-relief"),
    ("Wrist & Arm Mobility", "wrist-arm-mobility"),
    ("Ankle Mobility", "ankle-mobility"),
    ("Mobility for Seniors", "mobility-for-seniors"),
    ("Athlete Recovery", "athlete-recovery"),
    ("Flexibility Challenge", "flexibility-challenge"),
]

for index, (name, slug) in enumerate(CATEGORIES, start=1):

    folder = os.path.join(BASE_DIR, slug)

    icon_path = os.path.join(folder, "icon.jpg")
    cover_path = os.path.join(folder, "cover.jpg")

    if Category.objects.filter(slug=slug).exists():
        print(f"Already exists: {slug}")
        continue

    category = Category(
        name=name,
        slug=slug,
        description=f"{name} exercises and stretching programs.",
        sort_order=index,
        is_active=True,
    )

    if os.path.exists(icon_path):
        with open(icon_path, "rb") as f:
            category.icon.save(
                f"{slug}_icon.jpg",
                File(f),
                save=False
            )

    if os.path.exists(cover_path):
        with open(cover_path, "rb") as f:
            category.cover_image.save(
                f"{slug}_cover.jpg",
                File(f),
                save=False
            )

    category.save()

    print(f"Imported: {name}")

print("All categories imported.")