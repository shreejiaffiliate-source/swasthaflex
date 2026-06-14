import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "swastha.settings")
django.setup()

from django.core.files import File
from content.models import Category, Program

ASSET_DIR = "program_assets"

PROGRAMS = [
    {
        "category": "full-body-stretch",
        "title": "15 Min Full Body Stretch",
        "slug": "15-min-full-body-stretch",
        "difficulty": "beginner",
        "total_minutes": 15,
        "program_type": "stretch",
        "sort_order": 1,
        "description": "A complete full body stretching routine designed to reduce stiffness and improve flexibility from head to toe. This program is ideal for beginners who want a simple daily routine to feel lighter, move better, and build a healthy stretching habit.",
    },
    {
        "category": "office-stretch",
        "title": "5 Min Office Stretch",
        "slug": "5-min-office-stretch",
        "difficulty": "beginner",
        "total_minutes": 5,
        "program_type": "office",
        "sort_order": 2,
        "description": "A quick desk-friendly routine for people who sit for long hours. This program focuses on the neck, shoulders, wrists, and back to release stiffness during work breaks and improve comfort without needing any equipment.",
    },
    {
        "category": "neck-shoulder-relief",
        "title": "8 Min Neck Relief",
        "slug": "8-min-neck-relief",
        "difficulty": "beginner",
        "total_minutes": 8,
        "program_type": "pain_relief",
        "sort_order": 3,
        "description": "A gentle neck and shoulder relief routine created for users who experience tightness from phone use, computer work, or poor posture. The exercises are slow, safe, and focused on reducing tension while improving upper body mobility.",
    },
    {
        "category": "back-relief",
        "title": "7 Min Back Relief",
        "slug": "7-min-back-relief",
        "difficulty": "beginner",
        "total_minutes": 7,
        "program_type": "pain_relief",
        "sort_order": 4,
        "description": "A short recovery routine focused on easing back stiffness and improving spinal movement. This program includes gentle mobility exercises that help relax the lower back, improve posture, and support daily movement comfort.",
    },
    {
        "category": "lower-body-stretch",
        "title": "12 Min Lower Body Stretch",
        "slug": "12-min-lower-body-stretch",
        "difficulty": "intermediate",
        "total_minutes": 12,
        "program_type": "flexibility",
        "sort_order": 5,
        "description": "A lower body flexibility routine targeting hamstrings, calves, hips, and thighs. This program is useful after walking, workouts, or long sitting periods and helps improve leg mobility, balance, and range of motion.",
    },
    {
        "category": "yoga-mobility",
        "title": "10 Min Yoga Mobility",
        "slug": "10-min-yoga-mobility",
        "difficulty": "advanced",
        "total_minutes": 10,
        "program_type": "yoga",
        "sort_order": 6,
        "description": "A yoga-inspired mobility flow that combines controlled breathing with smooth full-body movement. This program helps improve flexibility, body control, balance, and calmness while giving the app a premium guided wellness experience.",
    },
    {
        "category": "morning-stretch",
        "title": "Morning Energy Flow",
        "slug": "morning-energy-flow",
        "difficulty": "beginner",
        "total_minutes": 10,
        "program_type": "morning",
        "sort_order": 7,
        "description": "A refreshing morning routine designed to wake up the body and prepare you for the day. It includes light mobility movements that improve circulation, reduce sleep stiffness, and help you start your morning with better energy.",
    },
    {
        "category": "bedtime-relaxation",
        "title": "Bedtime Relaxation Stretch",
        "slug": "bedtime-relaxation-stretch",
        "difficulty": "beginner",
        "total_minutes": 12,
        "program_type": "relaxation",
        "sort_order": 8,
        "description": "A calm bedtime stretching routine focused on relaxation, breathing, and gentle flexibility. This program helps the body slow down after a busy day and supports better rest by reducing tension in the back, hips, and shoulders.",
    },
    {
        "category": "posture-correction",
        "title": "Posture Fix Routine",
        "slug": "posture-fix-routine",
        "difficulty": "intermediate",
        "total_minutes": 15,
        "program_type": "posture",
        "sort_order": 9,
        "description": "A posture-focused routine built for users dealing with rounded shoulders, stiff neck, or long screen time. The program opens the chest, activates the upper back, and improves mobility patterns needed for a better upright posture.",
    },
    {
        "category": "spine-mobility",
        "title": "Spine Recovery Flow",
        "slug": "spine-recovery-flow",
        "difficulty": "intermediate",
        "total_minutes": 14,
        "program_type": "mobility",
        "sort_order": 10,
        "description": "A smooth spinal mobility routine designed to help the back move more freely. It includes rotation, extension, and gentle control exercises that support daily flexibility and reduce the feeling of a stiff or locked spine.",
    },
    {
        "category": "hip-flexibility",
        "title": "Hip Mobility Routine",
        "slug": "hip-mobility-routine",
        "difficulty": "intermediate",
        "total_minutes": 12,
        "program_type": "mobility",
        "sort_order": 11,
        "description": "A hip-focused mobility routine for users who sit for long periods or feel tightness in the lower body. The exercises help open the hips, improve movement comfort, and support better walking, squatting, and posture.",
    },
    {
        "category": "full-recovery-flow",
        "title": "Full Recovery Session",
        "slug": "full-recovery-session",
        "difficulty": "beginner",
        "total_minutes": 20,
        "program_type": "recovery",
        "sort_order": 12,
        "description": "A longer recovery session designed for days when the body feels tired, stiff, or overloaded. This program uses gentle stretches and relaxed pacing to support recovery, reduce body tension, and improve overall mobility.",
    },

    {
        "category": "leg-flexibility",
        "title": "Leg Flexibility Flow",
        "slug": "leg-flexibility-flow",
        "difficulty": "beginner",
        "total_minutes": 12,
        "program_type": "flexibility",
        "sort_order": 13,
        "description": "A focused leg flexibility routine designed to release tightness in the hamstrings, calves, and thighs. This program helps improve lower body comfort, walking movement, and daily mobility with simple guided stretches.",
    },
    {
        "category": "beginner-mobility",
        "title": "Beginner Mobility Flow",
        "slug": "beginner-mobility-flow",
        "difficulty": "beginner",
        "total_minutes": 10,
        "program_type": "mobility",
        "sort_order": 14,
        "description": "A simple beginner-friendly mobility routine created for users who are new to stretching. The movements are gentle, easy to follow, and designed to build confidence while improving flexibility and body control.",
    },
    {
        "category": "intermediate-mobility",
        "title": "Intermediate Mobility Flow",
        "slug": "intermediate-mobility-flow",
        "difficulty": "intermediate",
        "total_minutes": 15,
        "program_type": "mobility",
        "sort_order": 15,
        "description": "A balanced mobility routine for users who already have basic flexibility and want a deeper movement session. This program combines controlled stretches and mobility drills to improve range of motion and body stability.",
    },
    {
        "category": "advanced-flexibility",
        "title": "Advanced Flexibility Routine",
        "slug": "advanced-flexibility-routine",
        "difficulty": "advanced",
        "total_minutes": 20,
        "program_type": "flexibility",
        "sort_order": 16,
        "description": "A deeper flexibility routine designed for advanced users who want to improve mobility, control, and stretch tolerance. This program uses longer holds and stronger positions to challenge the body safely.",
    },
    {
        "category": "quick-5-min-stretch",
        "title": "Quick Daily Stretch",
        "slug": "quick-daily-stretch",
        "difficulty": "beginner",
        "total_minutes": 5,
        "program_type": "quick",
        "sort_order": 17,
        "description": "A fast daily stretch routine for busy users who want quick relief without a long workout. This program targets common stiffness areas and helps keep the body active in just a few minutes.",
    },
    {
        "category": "stress-relief-stretch",
        "title": "Stress Relief Flow",
        "slug": "stress-relief-flow",
        "difficulty": "beginner",
        "total_minutes": 15,
        "program_type": "relaxation",
        "sort_order": 18,
        "description": "A calming stretch flow designed to reduce body tension and support mental relaxation. The routine combines slow movement, gentle holds, and breathing-focused stretches for a peaceful recovery session.",
    },
    {
        "category": "daily-stretch-routine",
        "title": "Daily Stretch Routine",
        "slug": "daily-stretch-routine",
        "difficulty": "beginner",
        "total_minutes": 10,
        "program_type": "daily",
        "sort_order": 19,
        "description": "A practical everyday stretching routine built to support long-term mobility and reduce stiffness. This program is easy to repeat daily and helps users maintain a healthier movement habit.",
    },
    {
        "category": "core-mobility",
        "title": "Core Mobility Flow",
        "slug": "core-mobility-flow",
        "difficulty": "intermediate",
        "total_minutes": 12,
        "program_type": "mobility",
        "sort_order": 20,
        "description": "A core-focused mobility routine that improves trunk control, side-body flexibility, and posture support. This program helps the body move better during bending, twisting, and daily activities.",
    },
    {
        "category": "knee-pain-relief",
        "title": "Knee Recovery Routine",
        "slug": "knee-recovery-routine",
        "difficulty": "beginner",
        "total_minutes": 10,
        "program_type": "pain_relief",
        "sort_order": 21,
        "description": "A gentle knee-friendly recovery routine focused on improving lower body comfort and supporting joint movement. The exercises are low impact and designed to help users move carefully without unnecessary strain.",
    },
    {
        "category": "wrist-arm-mobility",
        "title": "Wrist And Arm Mobility",
        "slug": "wrist-and-arm-mobility",
        "difficulty": "beginner",
        "total_minutes": 8,
        "program_type": "mobility",
        "sort_order": 22,
        "description": "A useful routine for users who type, write, or use phones for long periods. This program targets wrists, forearms, and arms to reduce stiffness and improve upper limb comfort.",
    },
    {
        "category": "ankle-mobility",
        "title": "Ankle Mobility Routine",
        "slug": "ankle-mobility-routine",
        "difficulty": "beginner",
        "total_minutes": 8,
        "program_type": "mobility",
        "sort_order": 23,
        "description": "A simple ankle mobility routine designed to improve lower leg movement, balance, and walking comfort. The exercises help loosen the ankles and support smoother daily movement.",
    },
    {
        "category": "mobility-for-seniors",
        "title": "Senior Gentle Mobility",
        "slug": "senior-gentle-mobility",
        "difficulty": "beginner",
        "total_minutes": 12,
        "program_type": "senior",
        "sort_order": 24,
        "description": "A gentle mobility routine created for older adults or users who prefer slow, safe movement. This program focuses on comfort, balance, and easy stretching without intense positions.",
    },
    {
        "category": "athlete-recovery",
        "title": "Athlete Recovery Session",
        "slug": "athlete-recovery-session",
        "difficulty": "advanced",
        "total_minutes": 18,
        "program_type": "recovery",
        "sort_order": 25,
        "description": "A recovery-focused routine for active users and athletes who need deeper stretching after training. This program helps reduce muscle tightness, improve flexibility, and support better recovery between workouts.",
    },
    {
        "category": "flexibility-challenge",
        "title": "Flexibility Challenge Flow",
        "slug": "flexibility-challenge-flow",
        "difficulty": "intermediate",
        "total_minutes": 15,
        "program_type": "challenge",
        "sort_order": 26,
        "description": "A challenge-style flexibility routine designed to keep users consistent and motivated. The program combines full-body stretches with progressive mobility work to help users improve flexibility over time.",
    },
]

def first_file(folder, names):
    for name in names:
        path = os.path.join(folder, name)
        if os.path.exists(path):
            return path
    return None

for item in PROGRAMS:
    if Program.objects.filter(slug=item["slug"]).exists():
        print(f"Already exists: {item['title']}")
        continue

    category = Category.objects.filter(slug=item["category"]).first()
    if not category:
        print(f"Category not found: {item['category']}")
        continue

    program = Program(
        category=category,
        title=item["title"],
        slug=item["slug"],
        description=item["description"],
        difficulty=item["difficulty"],
        total_minutes=item["total_minutes"],
        program_type=item["program_type"],
        sort_order=item["sort_order"],
        is_premium=False,
        is_active=True,
    )

    folder = os.path.join(ASSET_DIR, item["slug"])
    cover_path = first_file(folder, ["cover.jpg", "cover.png", "cover.jpeg"])
    banner_path = first_file(folder, ["banner.jpg", "banner.png", "banner.jpeg"])

    if cover_path:
        with open(cover_path, "rb") as f:
            program.cover_image.save(
                f"{item['slug']}_cover.jpg",
                File(f),
                save=False,
            )

    if banner_path:
        with open(banner_path, "rb") as f:
            program.banner_image.save(
                f"{item['slug']}_banner.jpg",
                File(f),
                save=False,
            )

    program.save()
    print(f"Imported: {item['title']}")

print("All programs imported.")