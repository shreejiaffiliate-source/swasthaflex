import os
import requests

PEXELS_API_KEY = "DhateqU9Tbkf42kaTIbjXi8k5VvV2QQGp7RYWlNbGcX79ghaEuH072Rq"

EXERCISES = [
    "neck stretch exercise",
    "shoulder stretch exercise",
    "back pain stretch",
    "cat cow stretch",
    "child pose yoga",
    "cobra stretch",
    "hamstring stretch",
    "quad stretch",
    "calf stretch",
    "hip opener stretch",
    "butterfly stretch",
    "wrist stretch",
    "ankle mobility exercise",
    "morning stretch",
    "office stretch",
    "arm circle exercise",
    "upper trap stretch",
    "knee to chest stretch",
    "glute bridge exercise",
    "standing side stretch",
    "deep breathing exercise",
    "wall chest stretch",
    "spine rotation stretch",
    "pelvic tilt exercise",
    "bird dog exercise",
    "downward dog yoga",
    "happy baby pose yoga",
    "standing forward fold",
    "side lunge stretch",
    "thoracic twist stretch",
]

BASE_DIR = "exercise_videos"
os.makedirs(BASE_DIR, exist_ok=True)

headers = {
    "Authorization": PEXELS_API_KEY
}

for exercise in EXERCISES:
    folder_name = exercise.replace(" ", "_").replace("-", "_")
    folder_path = os.path.join(BASE_DIR, folder_name)
    os.makedirs(folder_path, exist_ok=True)

    url = "https://api.pexels.com/videos/search"
    params = {
        "query": exercise,
        "per_page": 1,
        "orientation": "landscape",
    }

    print(f"Searching video: {exercise}")

    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        print(f"Failed: {exercise} -> {response.text}")
        continue

    data = response.json()
    videos = data.get("videos", [])

    if not videos:
        print(f"No video found: {exercise}")
        continue

    video_files = videos[0].get("video_files", [])

    if not video_files:
        print(f"No video file found: {exercise}")
        continue

    mp4_files = [
        v for v in video_files
        if v.get("file_type") == "video/mp4"
    ]

    if not mp4_files:
        print(f"No MP4 found: {exercise}")
        continue

    selected_video = sorted(
        mp4_files,
        key=lambda x: x.get("width", 0),
    )[0]

    video_url = selected_video["link"]
    file_path = os.path.join(folder_path, f"{folder_name}.mp4")

    print(f"Downloading: {file_path}")

    video_response = requests.get(video_url, stream=True)

    with open(file_path, "wb") as file:
        for chunk in video_response.iter_content(chunk_size=1024 * 1024):
            if chunk:
                file.write(chunk)

    print(f"Downloaded: {file_path}")

print("All videos downloaded successfully.")