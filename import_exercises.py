import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "swastha.settings")
django.setup()

from django.core.files import File
from content.models import Exercise

THUMB_DIR = "exercise_thumbnails"
ANIMATION_DIR = "exercise_animations"
VIDEO_DIR = "exercise_videos"

EXERCISES = [
    {
        "name": "Neck Stretch",
        "slug": "neck-stretch",
        "body_area": "Neck",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "neck_stretch_exercise",
        "short": "A gentle neck mobility exercise designed to reduce stiffness, release tension, and improve comfort after long sitting or screen use.",
        "instructions": "Sit or stand with your back straight and shoulders relaxed. Slowly tilt your head to one side until you feel a mild stretch on the opposite side of your neck. Hold the position without forcing the movement. Breathe slowly and keep your shoulders down. Return to the center and repeat on the other side.",
    },
    {
        "name": "Shoulder Roll",
        "slug": "shoulder-roll",
        "body_area": "Shoulders",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "shoulder_roll_exercise",
        "short": "A simple shoulder movement that helps reduce upper body tightness and improves shoulder mobility.",
        "instructions": "Stand or sit upright with your arms relaxed by your sides. Slowly roll your shoulders forward in a circular motion. Keep the movement smooth and controlled. After a few repetitions, reverse the direction and roll your shoulders backward. Avoid lifting your neck or creating tension in your jaw.",
    },
    {
        "name": "Side Neck Bend",
        "slug": "side-neck-bend",
        "body_area": "Neck",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "side_neck_bend_stretch",
        "short": "A focused neck stretch that targets side neck tightness and helps improve daily comfort.",
        "instructions": "Sit tall and relax both shoulders. Gently bend your neck to one side, bringing your ear closer to your shoulder. Do not raise your shoulder. Hold the stretch with slow breathing. Return to the center carefully and repeat on the opposite side. Keep the movement pain-free and controlled.",
    },
    {
        "name": "Cat Cow",
        "slug": "cat-cow",
        "body_area": "Back",
        "duration": 40,
        "rest": 10,
        "calories": 4,
        "folder": "cat_cow_stretch",
        "short": "A spinal mobility exercise that gently moves the back through flexion and extension to reduce stiffness.",
        "instructions": "Start on your hands and knees with your wrists under your shoulders and knees under your hips. Inhale as you drop your belly and lift your chest slightly. Exhale as you round your back upward and tuck your chin. Move slowly between both positions while keeping your breathing steady.",
    },
    {
        "name": "Cobra Stretch",
        "slug": "cobra-stretch",
        "body_area": "Back",
        "duration": 30,
        "rest": 10,
        "calories": 4,
        "folder": "cobra_stretch",
        "short": "A gentle back extension stretch that opens the chest and helps reduce lower back stiffness.",
        "instructions": "Lie on your stomach with your palms placed near your chest. Keep your legs relaxed and press gently through your hands to lift your chest. Avoid pushing too high if you feel discomfort. Keep your shoulders away from your ears and breathe slowly. Lower down with control.",
    },
    {
        "name": "Child Pose",
        "slug": "child-pose",
        "body_area": "Back",
        "duration": 40,
        "rest": 10,
        "calories": 3,
        "folder": "child_pose_yoga",
        "short": "A relaxing stretch for the back, hips, and shoulders that supports recovery and calm breathing.",
        "instructions": "Kneel on the floor and sit your hips back toward your heels. Extend your arms forward and lower your chest toward the ground. Relax your neck and shoulders. Breathe deeply into your back and hold the position comfortably. Come up slowly when finished.",
    },
    {
        "name": "Hamstring Stretch",
        "slug": "hamstring-stretch",
        "body_area": "Legs",
        "duration": 30,
        "rest": 10,
        "calories": 4,
        "folder": "hamstring_stretch",
        "short": "A lower body stretch that targets the back of the thighs and improves leg flexibility.",
        "instructions": "Sit or stand with one leg extended comfortably. Keep your back long and slowly lean forward from your hips. Stop when you feel a gentle stretch behind your thigh. Avoid bouncing or rounding your back too much. Hold the stretch and breathe slowly before switching sides.",
    },
    {
        "name": "Quad Stretch",
        "slug": "quad-stretch",
        "body_area": "Legs",
        "duration": 30,
        "rest": 10,
        "calories": 4,
        "folder": "quad_stretch",
        "short": "A front-thigh stretch that helps release tight quadriceps and supports better lower body mobility.",
        "instructions": "Stand tall and hold a wall or chair for balance if needed. Bend one knee and bring your heel toward your hip. Hold your ankle gently and keep both knees close together. Keep your torso upright and avoid arching your back. Hold, then switch sides.",
    },
    {
        "name": "Butterfly Pose",
        "slug": "butterfly-pose",
        "body_area": "Hips",
        "duration": 40,
        "rest": 10,
        "calories": 3,
        "folder": "butterfly_pose_yoga",
        "short": "A hip-opening stretch that improves inner thigh flexibility and supports relaxed lower body movement.",
        "instructions": "Sit on the floor and bring the soles of your feet together. Hold your feet or ankles and allow your knees to move toward the ground. Sit tall through your spine. Gently lean forward if comfortable, keeping the movement slow and relaxed.",
    },
    {
        "name": "Seated Twist",
        "slug": "seated-twist",
        "body_area": "Back",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "seated_twist_stretch",
        "short": "A seated spinal rotation stretch that helps release back stiffness and improve trunk mobility.",
        "instructions": "Sit upright with your legs comfortable. Place one hand behind you and the other hand on the opposite thigh. Slowly rotate your upper body to one side while keeping your spine tall. Do not force the twist. Breathe deeply, return to center, and repeat on the other side.",
    },
    {
        "name": "Forward Fold",
        "slug": "forward-fold",
        "body_area": "Full Body",
        "duration": 40,
        "rest": 10,
        "calories": 4,
        "folder": "forward_fold_stretch",
        "short": "A calming stretch for the back, hamstrings, and hips that helps reduce full-body stiffness.",
        "instructions": "Stand with your feet hip-width apart. Slowly fold forward from your hips and let your upper body relax. Keep a soft bend in your knees if needed. Allow your head and arms to hang naturally. Breathe slowly and rise back up with control.",
    },
    {
        "name": "Hip Opener",
        "slug": "hip-opener",
        "body_area": "Hips",
        "duration": 40,
        "rest": 10,
        "calories": 4,
        "folder": "hip_opener_stretch",
        "short": "A hip mobility stretch designed to reduce tightness from sitting and improve lower body comfort.",
        "instructions": "Start in a comfortable position with one leg forward and the other leg extended or bent behind you. Keep your hips relaxed and slowly shift your weight forward until you feel a stretch. Keep the movement gentle and controlled. Hold with steady breathing, then switch sides.",
    },
    {
        "name": "Arm Circle",
        "slug": "arm-circle",
        "body_area": "Shoulders",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "arm_circle_exercise",
        "short": "A shoulder warm-up exercise that improves blood flow and prepares the upper body for movement.",
        "instructions": "Stand tall and extend your arms out to the sides. Make small controlled circles with your arms. Gradually increase the circle size while keeping your shoulders relaxed. After several repetitions, reverse the direction. Keep breathing normally throughout.",
    },
    {
        "name": "Shoulder Stretch",
        "slug": "shoulder-stretch",
        "body_area": "Shoulders",
        "duration": 40,
        "rest": 10,
        "calories": 3,
        "folder": "shoulder_stretch_exercise",
        "short": "A simple stretch to reduce shoulder tightness and improve upper body flexibility.",
        "instructions": "Bring one arm across your chest and hold it gently with your opposite hand. Keep your shoulder relaxed and avoid pulling too hard. Hold the stretch while breathing slowly. Release and repeat on the other side.",
    },
    {
        "name": "Upper Trap Stretch",
        "slug": "upper-trap-stretch",
        "body_area": "Neck",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "upper_trap_stretch",
        "short": "A targeted stretch for the upper trapezius muscles that helps reduce neck and shoulder tension.",
        "instructions": "Sit upright and place one hand under your thigh or behind your back. Gently tilt your head away from that side until you feel a stretch near the neck and shoulder. Keep your shoulders relaxed. Hold with slow breathing and repeat on the opposite side.",
    },
    {
        "name": "Knee To Chest",
        "slug": "knee-to-chest",
        "body_area": "Lower Back",
        "duration": 40,
        "rest": 10,
        "calories": 3,
        "folder": "knee_to_chest_stretch",
        "short": "A lower back relief stretch that gently relaxes the hips and lumbar spine.",
        "instructions": "Lie on your back with both legs extended or bent. Bring one knee toward your chest and hold it with both hands. Keep your shoulders relaxed and lower back comfortable. Hold the stretch with slow breathing, then switch legs.",
    },
    {
        "name": "Glute Bridge",
        "slug": "glute-bridge",
        "body_area": "Hips",
        "duration": 40,
        "rest": 10,
        "calories": 5,
        "folder": "glute_bridge_exercise",
        "short": "A gentle strengthening movement that activates the glutes and supports lower back stability.",
        "instructions": "Lie on your back with your knees bent and feet flat on the floor. Press through your heels and lift your hips upward. Keep your core lightly engaged and avoid over-arching your back. Lower down slowly and repeat with control.",
    },
    {
        "name": "Standing Side Stretch",
        "slug": "standing-side-stretch",
        "body_area": "Full Body",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "standing_side_stretch",
        "short": "A standing stretch that opens the sides of the body and improves full-body flexibility.",
        "instructions": "Stand with your feet hip-width apart. Raise one arm overhead and gently lean to the opposite side. Keep your chest open and avoid collapsing forward. Hold the stretch while breathing deeply, then repeat on the other side.",
    },
    {
        "name": "Side Bend Stretch",
        "slug": "side-bend-stretch",
        "body_area": "Core",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "side_bend_stretch",
        "short": "A core and side-body stretch that improves flexibility around the ribs, waist, and torso.",
        "instructions": "Stand or sit tall with your spine long. Reach one arm overhead and slowly bend to the opposite side. Keep the movement smooth and avoid twisting. Feel the stretch through your side body, then return to center and switch sides.",
    },
    {
        "name": "Deep Breathing Stretch",
        "slug": "deep-breathing-stretch",
        "body_area": "Relaxation",
        "duration": 60,
        "rest": 15,
        "calories": 2,
        "folder": "deep_breathing_yoga",
        "short": "A calming breathing-based stretch that supports relaxation, recovery, and stress relief.",
        "instructions": "Sit or lie down in a comfortable position. Relax your shoulders and close your eyes if comfortable. Inhale slowly through your nose and allow your chest and belly to expand. Exhale gently and release tension. Continue breathing deeply with a calm rhythm.",
    },
    {
        "name": "Wrist Stretch",
        "slug": "wrist-stretch",
        "body_area": "Arms",
        "duration": 30,
        "rest": 10,
        "calories": 2,
        "folder": "wrist_stretch",
        "short": "A helpful stretch for wrist and forearm tension caused by typing, phone use, or desk work.",
        "instructions": "Extend one arm forward with your palm facing down. Use your other hand to gently pull the fingers back toward your body. Hold without forcing the wrist. Then turn the palm upward and repeat. Switch sides and keep breathing normally.",
    },
    {
        "name": "Ankle Rotation",
        "slug": "ankle-rotation",
        "body_area": "Ankles",
        "duration": 30,
        "rest": 10,
        "calories": 2,
        "folder": "ankle_rotation_exercise",
        "short": "A simple ankle mobility exercise that helps improve circulation and lower leg movement.",
        "instructions": "Sit or stand with one foot slightly lifted. Slowly rotate your ankle in a circular motion. Keep the movement controlled and pain-free. Complete circles in one direction, then reverse. Repeat with the other ankle.",
    },
    {
        "name": "Calf Stretch",
        "slug": "calf-stretch",
        "body_area": "Legs",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "calf_stretch",
        "short": "A lower leg stretch that targets the calf muscles and supports better walking and mobility.",
        "instructions": "Stand facing a wall with one foot forward and the other foot behind. Keep the back heel on the floor and gently lean forward. Feel the stretch in the calf of the back leg. Hold with steady breathing and switch sides.",
    },
    {
        "name": "Wall Chest Stretch",
        "slug": "wall-chest-stretch",
        "body_area": "Chest",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "wall_chest_stretch",
        "short": "A chest-opening stretch that helps improve posture and reduce tightness from sitting.",
        "instructions": "Stand beside a wall and place your forearm or palm against it. Slowly rotate your body away from the wall until you feel a stretch across your chest and shoulder. Keep the stretch gentle. Hold, breathe, and repeat on the other side.",
    },
    {
        "name": "Spine Rotation",
        "slug": "spine-rotation",
        "body_area": "Spine",
        "duration": 40,
        "rest": 10,
        "calories": 3,
        "folder": "spine_rotation_stretch",
        "short": "A controlled spinal rotation exercise that helps improve back mobility and reduce stiffness.",
        "instructions": "Sit or stand tall with your core gently engaged. Rotate your upper body slowly to one side while keeping your hips stable. Pause briefly and breathe. Return to the center and rotate to the other side. Keep the movement smooth and comfortable.",
    },
    {
        "name": "Pelvic Tilt",
        "slug": "pelvic-tilt",
        "body_area": "Lower Back",
        "duration": 30,
        "rest": 10,
        "calories": 3,
        "folder": "pelvic_tilt_exercise",
        "short": "A gentle lower back mobility movement that improves control and reduces lumbar stiffness.",
        "instructions": "Lie on your back with knees bent and feet flat. Slowly tilt your pelvis to flatten your lower back toward the floor. Hold briefly, then relax back to neutral. Keep the movement small and controlled. Repeat with steady breathing.",
    },
    {
        "name": "Bird Dog Stretch",
        "slug": "bird-dog-stretch",
        "body_area": "Back",
        "duration": 40,
        "rest": 10,
        "calories": 5,
        "folder": "bird_dog_exercise",
        "short": "A stability exercise that supports the back, core, hips, and posture control.",
        "instructions": "Start on your hands and knees. Extend one arm forward and the opposite leg backward. Keep your hips level and your core stable. Hold briefly, then return to the starting position. Repeat on the other side with slow controlled movement.",
    },
    {
        "name": "Downward Dog",
        "slug": "downward-dog",
        "body_area": "Full Body",
        "duration": 45,
        "rest": 15,
        "calories": 5,
        "folder": "downward_dog_yoga",
        "short": "A full-body yoga stretch that lengthens the back, shoulders, hamstrings, and calves.",
        "instructions": "Start on your hands and knees. Lift your hips upward and back to form an inverted V shape. Press your hands into the floor and keep your spine long. Bend your knees slightly if needed. Breathe slowly and hold the position comfortably.",
    },
    {
        "name": "Happy Baby Pose",
        "slug": "happy-baby-pose",
        "body_area": "Hips",
        "duration": 45,
        "rest": 15,
        "calories": 3,
        "folder": "happy_baby_pose_yoga",
        "short": "A relaxing hip-opening pose that releases tension in the lower back and inner hips.",
        "instructions": "Lie on your back and bring your knees toward your chest. Hold the outside of your feet or behind your thighs. Gently open your knees wider and relax your lower back. Rock slightly if comfortable and breathe deeply.",
    },
    {
        "name": "Wall Shoulder Opener",
        "slug": "wall-shoulder-opener",
        "body_area": "Shoulders",
        "duration": 40,
        "rest": 10,
        "calories": 3,
        "folder": "wall_shoulder_opener",
        "short": "A shoulder mobility stretch using a wall to open the chest and improve upper body range.",
        "instructions": "Stand facing a wall and place both hands on it. Walk your feet back slightly and lower your chest toward the floor. Keep your arms long and shoulders relaxed. Hold the stretch while breathing slowly, then return upright.",
    },
    {
        "name": "Neck Rotation",
        "slug": "neck-rotation",
        "body_area": "Neck",
        "duration": 30,
        "rest": 10,
        "calories": 2,
        "folder": "neck_rotation_stretch",
        "short": "A gentle neck rotation movement that improves mobility and reduces stiffness from screen use.",
        "instructions": "Sit or stand upright. Slowly turn your head to one side as far as comfortable. Keep your chin level and shoulders relaxed. Pause briefly, return to center, and repeat on the other side. Do not force the range of motion.",
    },
    {
        "name": "Dynamic Leg Swing",
        "slug": "dynamic-leg-swing",
        "body_area": "Legs",
        "duration": 30,
        "rest": 10,
        "calories": 5,
        "folder": "dynamic_leg_swing",
        "short": "A dynamic lower body mobility movement that helps warm up the hips, hamstrings, and legs.",
        "instructions": "Stand tall and hold support if needed. Swing one leg forward and backward in a controlled motion. Keep your torso upright and avoid rushing. Complete the movement smoothly, then switch legs.",
    },
    {
        "name": "Side Lunge Stretch",
        "slug": "side-lunge-stretch",
        "body_area": "Legs",
        "duration": 40,
        "rest": 10,
        "calories": 5,
        "folder": "side_lunge_stretch",
        "short": "A lower body stretch that targets the inner thighs, hips, and legs for improved flexibility.",
        "instructions": "Stand with your feet wider than hip-width. Shift your weight to one side and bend that knee while keeping the other leg straighter. Keep your chest lifted and move slowly. Hold the stretch, return to center, and repeat on the other side.",
    },
    {
        "name": "Thoracic Twist",
        "slug": "thoracic-twist",
        "body_area": "Spine",
        "duration": 40,
        "rest": 10,
        "calories": 4,
        "folder": "thoracic_twist_stretch",
        "short": "A mid-back rotation stretch that improves thoracic mobility and supports better posture.",
        "instructions": "Sit, kneel, or lie in a comfortable position. Rotate your upper back slowly to one side while keeping your hips stable. Follow the movement with your eyes if comfortable. Hold briefly, return to center, and repeat on the other side.",
    },
]

def find_first_file(folder, extensions):
    if not os.path.exists(folder):
        return None
    for root, dirs, files in os.walk(folder):
        for file in files:
            if file.lower().endswith(extensions):
                return os.path.join(root, file)
    return None

for item in EXERCISES:
    if Exercise.objects.filter(slug=item["slug"]).exists():
        print(f"Already exists: {item['name']}")
        continue

    exercise = Exercise(
        name=item["name"],
        slug=item["slug"],
        short_description=item["short"],
        instructions=item["instructions"],
        difficulty="beginner",
        duration_seconds_default=item["duration"],
        rest_seconds_default=item["rest"],
        calories_estimate=item["calories"],
        body_area=item["body_area"],
        is_premium=False,
        is_active=True,
    )

    thumb_path = find_first_file(
        os.path.join(THUMB_DIR, item["folder"]),
        (".jpg", ".jpeg", ".png"),
    )

    animation_path = find_first_file(
        os.path.join(ANIMATION_DIR, item["folder"]),
        (".mp4", ".mov", ".mkv", ".gif"),
    )

    video_path = find_first_file(
        os.path.join(VIDEO_DIR, item["folder"]),
        (".mp4", ".mov", ".mkv"),
    )

    if thumb_path:
        with open(thumb_path, "rb") as f:
            exercise.thumbnail.save(
                os.path.basename(thumb_path),
                File(f),
                save=False,
            )

    if animation_path:
        with open(animation_path, "rb") as f:
            exercise.animation_file.save(
                os.path.basename(animation_path),
                File(f),
                save=False,
            )

    if video_path:
        with open(video_path, "rb") as f:
            exercise.video_file.save(
                os.path.basename(video_path),
                File(f),
                save=False,
            )

    exercise.save()
    print(f"Imported: {item['name']}")

print("All exercises imported.")