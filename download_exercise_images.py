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
]

BASE_DIR = "exercise_images"
os.makedirs(BASE_DIR, exist_ok=True)

headers = {
    "Authorization": PEXELS_API_KEY
}

for exercise in EXERCISES:
    folder_name = exercise.replace(" ", "_").replace("-", "_")
    folder_path = os.path.join(BASE_DIR, folder_name)
    os.makedirs(folder_path, exist_ok=True)

    url = "https://api.pexels.com/v1/search"
    params = {
        "query": exercise,
        "per_page": 3,
        "orientation": "landscape",
    }

    print(f"Searching: {exercise}")

    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        print(f"Failed: {exercise} -> {response.text}")
        continue

    data = response.json()
    photos = data.get("photos", [])

    for index, photo in enumerate(photos, start=1):
        image_url = photo["src"]["large"]
        image_data = requests.get(image_url).content

        file_path = os.path.join(folder_path, f"{folder_name}_{index}.jpg")

        with open(file_path, "wb") as file:
            file.write(image_data)

        print(f"Downloaded: {file_path}")

print("All images downloaded successfully.")