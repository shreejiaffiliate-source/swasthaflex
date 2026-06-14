import webbrowser
import time

searches = [
    "Neck Stretch lottie animation",
    "Shoulder Roll lottie animation",
    "Side Neck Bend lottie animation",
    "Cat Cow yoga lottie animation",
    "Cobra Pose lottie animation",
    "Child Pose yoga lottie animation",
    "Hamstring Stretch lottie animation",
    "Quad Stretch lottie animation",
    "Butterfly Pose lottie animation",
    "Seated Twist lottie animation",
    "Forward Fold lottie animation",
    "Hip Opener lottie animation",
    "Arm Circle lottie animation",
    "Shoulder Stretch lottie animation",
    "Upper Trap Stretch lottie animation",
    "Knee To Chest lottie animation",
    "Glute Bridge lottie animation",
    "Standing Side Stretch lottie animation",
    "Side Bend Stretch lottie animation",
    "Breathing Exercise lottie animation",
    "Wrist Stretch lottie animation",
    "Ankle Rotation lottie animation",
    "Calf Stretch lottie animation",
    "Wall Chest Stretch lottie animation",
    "Spine Rotation lottie animation",
    "Pelvic Tilt lottie animation",
    "Bird Dog lottie animation",
    "Downward Dog lottie animation",
    "Happy Baby Pose lottie animation",
    "Wall Shoulder Opener lottie animation",
    "Neck Rotation lottie animation",
    "Dynamic Leg Swing lottie animation",
    "Side Lunge Stretch lottie animation",
    "Thoracic Twist lottie animation",
]

for q in searches:
    webbrowser.open(f"https://www.google.com/search?q=site:lottiefiles.com+{q.replace(' ', '+')}")
    time.sleep(1)