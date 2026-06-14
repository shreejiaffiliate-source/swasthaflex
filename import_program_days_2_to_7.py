import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "swastha.settings")
django.setup()

from content.models import Program, ProgramDay

DAY_TEMPLATES = {
    2: {
        "title": "Recovery Mobility Flow",
        "description": (
            "A smooth recovery-focused mobility session designed to reduce "
            "muscle stiffness and improve movement quality throughout the body. "
            "This routine uses controlled stretches and gentle mobility work "
            "to help users recover comfortably while supporting flexibility "
            "and posture improvement."
        ),
    },

    3: {
        "title": "Deep Stretch Session",
        "description": (
            "A deeper flexibility session focused on improving range of motion "
            "and helping the body release long-held tension. The exercises "
            "combine slow stretching and controlled breathing to improve "
            "mobility safely and effectively."
        ),
    },

    4: {
        "title": "Flexibility Reset Flow",
        "description": (
            "A balanced stretching and mobility routine created to reset the "
            "body after busy daily activity. This session improves circulation, "
            "reduces tightness, and supports better movement comfort through "
            "smooth full body flexibility exercises."
        ),
    },

    5: {
        "title": "Energy Stretch Routine",
        "description": (
            "An energizing movement session designed to wake up the muscles "
            "and improve body activation. This routine combines mobility and "
            "light stretching exercises to help users feel refreshed, active, "
            "and physically prepared for daily movement."
        ),
    },

    6: {
        "title": "Balance And Mobility Session",
        "description": (
            "A mobility-focused session designed to improve movement control, "
            "flexibility, and body balance. The exercises help users move more "
            "smoothly while improving coordination and reducing stiffness in "
            "the joints and muscles."
        ),
    },

    7: {
        "title": "Full Recovery Stretch Session",
        "description": (
            "A complete recovery and relaxation session focused on helping the "
            "body feel lighter, calmer, and more flexible. This routine uses "
            "gentle full body stretches and slow movement patterns to support "
            "muscle recovery and long-term mobility improvement."
        ),
    },
}


PROGRAM_MINUTES = {
    "15-min-full-body-stretch": 15,
    "5-min-office-stretch": 5,
    "8-min-neck-relief": 8,
    "7-min-back-relief": 7,
    "12-min-lower-body-stretch": 12,
    "10-min-yoga-mobility": 10,
    "morning-energy-flow": 10,
    "bedtime-relaxation-stretch": 12,
    "posture-fix-routine": 15,
    "spine-recovery-flow": 14,
    "hip-mobility-routine": 12,
    "full-recovery-session": 20,
    "leg-flexibility-flow": 12,
    "beginner-mobility-flow": 10,
    "intermediate-mobility-flow": 15,
    "advanced-flexibility-routine": 20,
    "quick-daily-stretch": 5,
    "stress-relief-flow": 15,
    "daily-stretch-routine": 10,
    "core-mobility-flow": 12,
    "knee-recovery-routine": 10,
    "wrist-and-arm-mobility": 8,
    "ankle-mobility-routine": 8,
    "senior-gentle-mobility": 12,
    "athlete-recovery-session": 18,
    "flexibility-challenge-flow": 15,
}

created = 0
skipped = 0

for slug, minutes in PROGRAM_MINUTES.items():

    program = Program.objects.filter(slug=slug).first()

    if not program:
        print(f"Program not found: {slug}")
        continue

    for day_number, template in DAY_TEMPLATES.items():

        if ProgramDay.objects.filter(
            program=program,
            day_number=day_number
        ).exists():

            print(
                f"Already exists: "
                f"{program.title} Day {day_number}"
            )

            skipped += 1
            continue

        ProgramDay.objects.create(
            program=program,
            day_number=day_number,
            title=f"Day {day_number} - {template['title']}",
            description=template["description"],
            estimated_minutes=minutes,
        )

        print(
            f"Created: "
            f"{program.title} Day {day_number}"
        )

        created += 1

print()
print(f"Created: {created}")
print(f"Skipped: {skipped}")
print("Program days Day 2 to Day 7 imported.")