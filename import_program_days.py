import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "swastha.settings")
django.setup()

from content.models import Program, ProgramDay

PROGRAM_DAYS = [
    {
        "program": "15-min-full-body-stretch",
        "day": 1,
        "title": "Day 1 - Full Body Activation",
        "minutes": 15,
        "description": "A balanced full body stretching session designed to wake up the muscles, improve flexibility, and release stiffness from daily inactivity. This routine combines neck, shoulder, back, hip, and leg movements to help the entire body feel lighter and more mobile.",
    },
    {
        "program": "5-min-office-stretch",
        "day": 1,
        "title": "Day 1 - Office Recovery Flow",
        "minutes": 5,
        "description": "A quick desk recovery routine focused on the areas most affected by long sitting and screen use. The session targets neck tension, shoulder stiffness, wrist tightness, and upper back discomfort with simple stretches that can be performed easily during work breaks.",
    },
    {
        "program": "8-min-neck-relief",
        "day": 1,
        "title": "Day 1 - Neck Relax Session",
        "minutes": 8,
        "description": "A gentle neck mobility and relaxation routine created to reduce stiffness caused by poor posture, long screen time, and stress. The exercises improve neck movement, release upper trap tension, and support better daily comfort.",
    },
    {
        "program": "7-min-back-relief",
        "day": 1,
        "title": "Day 1 - Back Mobility Reset",
        "minutes": 7,
        "description": "A short lower and upper back recovery session designed to improve spinal movement and reduce body stiffness. The exercises focus on gentle mobility, safe stretching, and posture support to help users move more comfortably.",
    },
    {
        "program": "12-min-lower-body-stretch",
        "day": 1,
        "title": "Day 1 - Lower Body Flexibility",
        "minutes": 12,
        "description": "A complete lower body flexibility routine focused on the hips, thighs, calves, and hamstrings. This session helps release tightness, improve mobility, and support better movement after walking, workouts, or long sitting periods.",
    },
    {
        "program": "10-min-yoga-mobility",
        "day": 1,
        "title": "Day 1 - Yoga Mobility Flow",
        "minutes": 10,
        "description": "A smooth yoga-inspired mobility flow combining breathing, flexibility, and balance work. This session improves body awareness and helps users feel calmer while increasing movement quality throughout the body.",
    },
    {
        "program": "morning-energy-flow",
        "day": 1,
        "title": "Day 1 - Morning Wake Up",
        "minutes": 10,
        "description": "A refreshing morning stretching routine designed to activate the body and improve circulation after waking up. The movements help reduce stiffness, increase energy, and prepare the body for the day ahead.",
    },
    {
        "program": "bedtime-relaxation-stretch",
        "day": 1,
        "title": "Day 1 - Night Relax Flow",
        "minutes": 12,
        "description": "A calming nighttime stretching session designed to relax the body and reduce tension before sleep. The routine uses slow movements and gentle breathing-focused stretches to create a peaceful recovery experience.",
    },
    {
        "program": "posture-fix-routine",
        "day": 1,
        "title": "Day 1 - Posture Improvement",
        "minutes": 15,
        "description": "A posture-focused routine designed to improve alignment and reduce tightness caused by long sitting or poor body mechanics. This session targets the chest, shoulders, upper back, and neck to support healthier posture habits.",
    },
    {
        "program": "spine-recovery-flow",
        "day": 1,
        "title": "Day 1 - Spine Mobility Session",
        "minutes": 14,
        "description": "A controlled spinal mobility session focused on improving rotation, flexibility, and movement comfort throughout the back. The exercises are smooth and recovery-based, helping the spine move more naturally.",
    },
    {
        "program": "hip-mobility-routine",
        "day": 1,
        "title": "Day 1 - Hip Opening Routine",
        "minutes": 12,
        "description": "A hip-focused flexibility session created to reduce tightness caused by inactivity and sitting. This routine improves hip mobility, lower body comfort, and movement quality during daily activities.",
    },
    {
        "program": "full-recovery-session",
        "day": 1,
        "title": "Day 1 - Recovery Stretch Session",
        "minutes": 20,
        "description": "A complete recovery routine for users who feel physically tired, tight, or stressed. This session combines gentle stretching and relaxed pacing to support muscle recovery and improve overall body comfort.",
    },
    {
        "program": "leg-flexibility-flow",
        "day": 1,
        "title": "Day 1 - Leg Stretch Routine",
        "minutes": 12,
        "description": "A lower body flexibility session focused on improving hamstring, calf, and thigh mobility. The exercises help release stiffness and improve movement quality in the legs.",
    },
    {
        "program": "beginner-mobility-flow",
        "day": 1,
        "title": "Day 1 - Beginner Stretch Flow",
        "minutes": 10,
        "description": "An easy beginner-friendly stretching routine designed to improve movement confidence and basic flexibility. The exercises are simple, safe, and comfortable for new users.",
    },
    {
        "program": "intermediate-mobility-flow",
        "day": 1,
        "title": "Day 1 - Intermediate Mobility",
        "minutes": 15,
        "description": "A moderate-level mobility session combining flexibility and controlled movement exercises. This routine is ideal for users ready to progress beyond beginner stretching.",
    },
    {
        "program": "advanced-flexibility-routine",
        "day": 1,
        "title": "Day 1 - Deep Flexibility Flow",
        "minutes": 20,
        "description": "A deeper flexibility session designed for advanced users who want stronger mobility work and longer stretch holds. The exercises challenge flexibility while maintaining safe movement patterns.",
    },
    {
        "program": "quick-daily-stretch",
        "day": 1,
        "title": "Day 1 - Quick Stretch Break",
        "minutes": 5,
        "description": "A fast full-body stretching session created for busy users who want quick stiffness relief and better movement without spending much time exercising.",
    },
    {
        "program": "stress-relief-flow",
        "day": 1,
        "title": "Day 1 - Stress Relief Session",
        "minutes": 15,
        "description": "A calm flexibility routine focused on reducing physical tension and promoting relaxation. The exercises combine breathing and smooth movement for a peaceful recovery experience.",
    },
    {
        "program": "daily-stretch-routine",
        "day": 1,
        "title": "Day 1 - Everyday Mobility",
        "minutes": 10,
        "description": "A practical daily stretching session that supports long-term flexibility, mobility, and body comfort. The exercises are simple enough to repeat every day.",
    },
    {
        "program": "core-mobility-flow",
        "day": 1,
        "title": "Day 1 - Core Activation Flow",
        "minutes": 12,
        "description": "A mobility-focused session targeting the core, side body, and trunk muscles. The exercises improve balance, stability, and movement control during daily activities.",
    },
    {
        "program": "knee-recovery-routine",
        "day": 1,
        "title": "Day 1 - Knee Comfort Session",
        "minutes": 10,
        "description": "A gentle knee-friendly mobility routine designed to support lower body movement and reduce stiffness without placing heavy stress on the joints.",
    },
    {
        "program": "wrist-and-arm-mobility",
        "day": 1,
        "title": "Day 1 - Wrist Mobility Flow",
        "minutes": 8,
        "description": "A focused wrist and arm mobility routine designed for users who type, write, or use devices for long periods. The exercises help reduce tension and improve upper limb movement.",
    },
    {
        "program": "ankle-mobility-routine",
        "day": 1,
        "title": "Day 1 - Ankle Mobility Session",
        "minutes": 8,
        "description": "A simple ankle movement routine designed to improve flexibility, circulation, and walking comfort through controlled lower leg mobility exercises.",
    },
    {
        "program": "senior-gentle-mobility",
        "day": 1,
        "title": "Day 1 - Gentle Senior Flow",
        "minutes": 12,
        "description": "A safe and slow mobility routine designed for seniors or users who prefer light movement sessions. The exercises focus on comfort, balance, and gentle stretching.",
    },
    {
        "program": "athlete-recovery-session",
        "day": 1,
        "title": "Day 1 - Athlete Recovery Flow",
        "minutes": 18,
        "description": "A deeper recovery routine designed for active users and athletes who need mobility work after training sessions. The exercises improve flexibility and help reduce muscle tightness.",
    },
    {
        "program": "flexibility-challenge-flow",
        "day": 1,
        "title": "Day 1 - Flexibility Challenge",
        "minutes": 15,
        "description": "A challenge-focused stretching routine created to improve consistency and flexibility progression. The session combines full-body stretches and mobility work to push flexibility safely.",
    },
]

for item in PROGRAM_DAYS:

    program = Program.objects.filter(
        slug=item["program"]
    ).first()

    if not program:
        print(f"Program not found: {item['program']}")
        continue

    if ProgramDay.objects.filter(
        program=program,
        day_number=item["day"]
    ).exists():
        print(f"Already exists: {program.title}")
        continue

    ProgramDay.objects.create(
        program=program,
        day_number=item["day"],
        title=item["title"],
        description=item["description"],
        estimated_minutes=item["minutes"],
    )

    print(f"Imported: {item['title']}")

print("All program days imported.")