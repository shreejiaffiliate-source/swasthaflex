import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "swastha.settings")
django.setup()

from content.models import Program, ProgramDay, Exercise, ProgramDayExercise


PLANS = {
    2: ["cat-cow", "child-pose", "forward-fold", "hip-opener", "hamstring-stretch"],
    3: ["neck-stretch", "shoulder-stretch", "spine-rotation", "butterfly-pose", "happy-baby-pose"],
    4: ["standing-side-stretch", "arm-circle", "glute-bridge", "side-lunge-stretch", "calf-stretch"],
    5: ["deep-breathing-stretch", "upper-trap-stretch", "wall-chest-stretch", "pelvic-tilt", "child-pose"],
    6: ["bird-dog-stretch", "thoracic-twist", "dynamic-leg-swing", "downward-dog", "hip-opener"],
    7: ["deep-breathing-stretch", "cat-cow", "forward-fold", "butterfly-pose", "happy-baby-pose"],
}

PROGRAMS = [
    "15-min-full-body-stretch",
    "5-min-office-stretch",
    "8-min-neck-relief",
    "7-min-back-relief",
    "12-min-lower-body-stretch",
    "10-min-yoga-mobility",
    "morning-energy-flow",
    "bedtime-relaxation-stretch",
    "posture-fix-routine",
    "spine-recovery-flow",
    "hip-mobility-routine",
    "full-recovery-session",
    "leg-flexibility-flow",
    "beginner-mobility-flow",
    "intermediate-mobility-flow",
    "advanced-flexibility-routine",
    "quick-daily-stretch",
    "stress-relief-flow",
    "daily-stretch-routine",
    "core-mobility-flow",
    "knee-recovery-routine",
    "wrist-and-arm-mobility",
    "ankle-mobility-routine",
    "senior-gentle-mobility",
    "athlete-recovery-session",
    "flexibility-challenge-flow",
]

created = 0
skipped = 0
missing = 0

for program_slug in PROGRAMS:
    program = Program.objects.filter(slug=program_slug).first()

    if not program:
        print(f"Program not found: {program_slug}")
        missing += 1
        continue

    for day_number, exercise_slugs in PLANS.items():
        day = ProgramDay.objects.filter(
            program=program,
            day_number=day_number,
        ).first()

        if not day:
            print(f"Program day not found: {program.title} Day {day_number}")
            missing += 1
            continue

        for sequence, exercise_slug in enumerate(exercise_slugs, start=1):
            exercise = Exercise.objects.filter(slug=exercise_slug).first()

            if not exercise:
                print(f"Exercise not found: {exercise_slug}")
                missing += 1
                continue

            if ProgramDayExercise.objects.filter(
                program_day=day,
                exercise=exercise,
            ).exists():
                print(f"Already exists: {day.title} -> {exercise.name}")
                skipped += 1
                continue

            ProgramDayExercise.objects.create(
                program_day=day,
                exercise=exercise,
                sequence=sequence,
                duration_seconds=exercise.duration_seconds_default,
                rest_seconds=exercise.rest_seconds_default,
            )

            print(f"Added: {day.title} -> {sequence}. {exercise.name}")
            created += 1

print()
print("Program day exercises Day 2 to Day 7 import completed.")
print(f"Created: {created}")
print(f"Skipped: {skipped}")
print(f"Missing: {missing}")