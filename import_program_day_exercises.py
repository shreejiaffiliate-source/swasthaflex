import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "swastha.settings")
django.setup()

from content.models import Program, ProgramDay, Exercise, ProgramDayExercise

# Full Day-1 exercise mapping for all 26 programs.
# Uses slugs instead of names, so spelling/title mismatch will not break import.

DATA = [
    {"program": "15-min-full-body-stretch", "day": 1, "exercises": ["neck-stretch", "shoulder-roll", "cat-cow", "cobra-stretch", "child-pose", "forward-fold", "hip-opener"]},
    {"program": "5-min-office-stretch", "day": 1, "exercises": ["neck-stretch", "shoulder-roll", "side-neck-bend", "wrist-stretch", "standing-side-stretch"]},
    {"program": "8-min-neck-relief", "day": 1, "exercises": ["neck-stretch", "side-neck-bend", "neck-rotation", "upper-trap-stretch", "shoulder-stretch", "deep-breathing-stretch"]},
    {"program": "7-min-back-relief", "day": 1, "exercises": ["cat-cow", "cobra-stretch", "child-pose", "pelvic-tilt", "seated-twist", "bird-dog-stretch"]},
    {"program": "12-min-lower-body-stretch", "day": 1, "exercises": ["hamstring-stretch", "quad-stretch", "calf-stretch", "butterfly-pose", "hip-opener", "side-lunge-stretch", "dynamic-leg-swing"]},
    {"program": "10-min-yoga-mobility", "day": 1, "exercises": ["cat-cow", "cobra-stretch", "downward-dog", "child-pose", "happy-baby-pose", "spine-rotation"]},
    {"program": "morning-energy-flow", "day": 1, "exercises": ["standing-side-stretch", "arm-circle", "shoulder-roll", "forward-fold", "hip-opener", "dynamic-leg-swing"]},
    {"program": "bedtime-relaxation-stretch", "day": 1, "exercises": ["deep-breathing-stretch", "child-pose", "forward-fold", "butterfly-pose", "happy-baby-pose"]},
    {"program": "posture-fix-routine", "day": 1, "exercises": ["wall-chest-stretch", "shoulder-roll", "upper-trap-stretch", "spine-rotation", "wall-shoulder-opener", "standing-side-stretch"]},
    {"program": "spine-recovery-flow", "day": 1, "exercises": ["cat-cow", "spine-rotation", "thoracic-twist", "seated-twist", "pelvic-tilt", "child-pose"]},
    {"program": "hip-mobility-routine", "day": 1, "exercises": ["hip-opener", "butterfly-pose", "happy-baby-pose", "glute-bridge", "side-lunge-stretch", "knee-to-chest"]},
    {"program": "full-recovery-session", "day": 1, "exercises": ["deep-breathing-stretch", "neck-stretch", "shoulder-roll", "cat-cow", "child-pose", "forward-fold", "hip-opener", "hamstring-stretch"]},
    {"program": "leg-flexibility-flow", "day": 1, "exercises": ["hamstring-stretch", "quad-stretch", "calf-stretch", "dynamic-leg-swing", "side-lunge-stretch", "butterfly-pose"]},
    {"program": "beginner-mobility-flow", "day": 1, "exercises": ["neck-stretch", "shoulder-roll", "standing-side-stretch", "cat-cow", "child-pose"]},
    {"program": "intermediate-mobility-flow", "day": 1, "exercises": ["arm-circle", "cat-cow", "spine-rotation", "hip-opener", "glute-bridge", "dynamic-leg-swing"]},
    {"program": "advanced-flexibility-routine", "day": 1, "exercises": ["downward-dog", "forward-fold", "side-lunge-stretch", "happy-baby-pose", "thoracic-twist", "spine-rotation"]},
    {"program": "quick-daily-stretch", "day": 1, "exercises": ["neck-stretch", "shoulder-roll", "standing-side-stretch", "forward-fold", "deep-breathing-stretch"]},
    {"program": "stress-relief-flow", "day": 1, "exercises": ["deep-breathing-stretch", "neck-stretch", "child-pose", "forward-fold", "butterfly-pose", "happy-baby-pose"]},
    {"program": "daily-stretch-routine", "day": 1, "exercises": ["neck-stretch", "shoulder-roll", "cat-cow", "standing-side-stretch", "hamstring-stretch", "hip-opener"]},
    {"program": "core-mobility-flow", "day": 1, "exercises": ["side-bend-stretch", "spine-rotation", "thoracic-twist", "bird-dog-stretch", "glute-bridge", "pelvic-tilt"]},
    {"program": "knee-recovery-routine", "day": 1, "exercises": ["quad-stretch", "hamstring-stretch", "calf-stretch", "glute-bridge", "knee-to-chest", "ankle-rotation"]},
    {"program": "wrist-and-arm-mobility", "day": 1, "exercises": ["wrist-stretch", "arm-circle", "shoulder-roll", "shoulder-stretch", "wall-chest-stretch"]},
    {"program": "ankle-mobility-routine", "day": 1, "exercises": ["ankle-rotation", "calf-stretch", "dynamic-leg-swing", "quad-stretch", "hamstring-stretch"]},
    {"program": "senior-gentle-mobility", "day": 1, "exercises": ["deep-breathing-stretch", "neck-stretch", "shoulder-roll", "wrist-stretch", "ankle-rotation", "seated-twist"]},
    {"program": "athlete-recovery-session", "day": 1, "exercises": ["downward-dog", "hamstring-stretch", "quad-stretch", "hip-opener", "side-lunge-stretch", "thoracic-twist", "child-pose"]},
    {"program": "flexibility-challenge-flow", "day": 1, "exercises": ["forward-fold", "butterfly-pose", "hip-opener", "downward-dog", "side-lunge-stretch", "happy-baby-pose", "deep-breathing-stretch"]},
]

created = 0
skipped = 0
missing = 0

for item in DATA:
    program = Program.objects.filter(slug=item["program"]).first()

    if not program:
        print(f"Program not found: {item['program']}")
        missing += 1
        continue

    day = ProgramDay.objects.filter(program=program, day_number=item["day"]).first()

    if not day:
        print(f"Program day not found: {program.title} Day {item['day']}")
        missing += 1
        continue

    for sequence, exercise_slug in enumerate(item["exercises"], start=1):
        exercise = Exercise.objects.filter(slug=exercise_slug).first()

        if not exercise:
            print(f"Exercise not found: {exercise_slug}")
            missing += 1
            continue

        exists = ProgramDayExercise.objects.filter(program_day=day, exercise=exercise).exists()

        if exists:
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

print("Program day exercises import completed.")
print(f"Created: {created}")
print(f"Skipped: {skipped}")
print(f"Missing: {missing}")
