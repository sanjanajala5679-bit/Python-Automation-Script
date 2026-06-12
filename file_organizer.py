import os
import shutil
from datetime import datetime

folder_path = input("Enter folder path: ")

try:
    if not os.path.exists(folder_path):
        raise FileNotFoundError("Folder does not exist!")

    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".txt", ".docx"],
        "Videos": [".mp4", ".avi", ".mkv"]
    }

    log_file = open("operation_log.txt", "a")

    for file in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):

            moved = False

            for category, extensions in categories.items():

                if os.path.splitext(file)[1].lower() in extensions:

                    category_folder = os.path.join(
                        folder_path, category
                    )

                    os.makedirs(category_folder, exist_ok=True)

                    shutil.move(
                        file_path,
                        os.path.join(category_folder, file)
                    )

                    log_file.write(
                        f"{datetime.now()} - {file} moved to {category}\n"
                    )

                    moved = True
                    break

            if not moved:

                other_folder = os.path.join(
                    folder_path, "Others"
                )

                os.makedirs(other_folder, exist_ok=True)

                shutil.move(
                    file_path,
                    os.path.join(other_folder, file)
                )

                log_file.write(
                    f"{datetime.now()} - {file} moved to Others\n"
                )

    log_file.close()

    print("Files organized successfully!")

except Exception as e:
    print("Error:", e)


