import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "swastha.settings")
django.setup()

from content.models import Challenge

CHALLENGES = [

    {
        "title": "7 Day Stretch Challenge",
        "slug": "7-day-stretch-challenge",
        "days": 7,
        "description": (
            "A beginner-friendly 7 day flexibility challenge designed to "
            "improve overall body mobility, reduce stiffness, and help users "
            "build a healthy daily stretching habit. Each day includes gentle "
            "full body exercises focused on posture, flexibility, relaxation, "
            "and recovery. Perfect for users starting their fitness journey "
            "or returning to regular movement practice."
        ),
    },

    {
        "title": "14 Day Flexibility Challenge",
        "slug": "14-day-flexibility-challenge",
        "days": 14,
        "description": (
            "A complete two-week flexibility challenge focused on improving "
            "mobility in the hips, legs, spine, shoulders, and neck. This "
            "challenge gradually increases stretching intensity while helping "
            "users improve movement quality, body balance, and recovery. "
            "Ideal for users who want consistent flexibility progress."
        ),
    },

    {
        "title": "Morning Mobility Challenge",
        "slug": "morning-mobility-challenge",
        "days": 7,
        "description": (
            "A refreshing morning mobility challenge designed to energize the "
            "body and improve movement early in the day. The routines focus "
            "on waking up stiff muscles, improving circulation, and preparing "
            "the body for daily activities through smooth stretching sessions."
        ),
    },

    {
        "title": "Posture Fix Challenge",
        "slug": "posture-fix-challenge",
        "days": 10,
        "description": (
            "A posture improvement challenge focused on reducing neck, "
            "shoulder, and back tension caused by long sitting and poor body "
            "alignment. The challenge combines mobility exercises and posture "
            "correction stretches to help users stand, sit, and move more "
            "comfortably in daily life."
        ),
    },

    {
        "title": "Stress Relief Stretch Challenge",
        "slug": "stress-relief-stretch-challenge",
        "days": 7,
        "description": (
            "A calming stretching challenge designed to reduce physical and "
            "mental tension through slow flexibility exercises and breathing "
            "focused movement. The routines help users relax the body, improve "
            "mobility, and feel more refreshed after stressful daily routines."
        ),
    },

]

created = 0
skipped = 0

for item in CHALLENGES:

    if Challenge.objects.filter(slug=item["slug"]).exists():
        print(f"Already exists: {item['title']}")
        skipped += 1
        continue

    Challenge.objects.create(
        title=item["title"],
        slug=item["slug"],
        description=item["description"],
        duration_days=item["days"],
        is_active=True,
    )

    print(f"Imported: {item['title']}")
    created += 1

print("Challenges import completed.")
print(f"Created: {created}")
print(f"Skipped: {skipped}")