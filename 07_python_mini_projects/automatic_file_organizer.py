
# Automatic File Organizer

import os
import shutil

# Function to organize files
def organize_files():

    # Ask user for folder path
    folder_path = input("Enter folder path to organize: ")

    # Check whether folder exists
    if not os.path.isdir(folder_path):
        print("Folder does not exist!")
        return

    # Create categories based on file extensions
    file_categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".docx", ".txt", ".doc"],
        "Videos": [".mp4", ".mkv", ".avi"],
        "Music": [".mp3", ".wav"],
        "Python_Files": [".py"],
        "Other_Files": []
    }

    # Read all items inside the folder
    for file_name in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file_name)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, extension = os.path.splitext(file_name)

        # Find the correct category
        category_found = False

        for category, extensions in file_categories.items():

            if extension.lower() in extensions:

                destination_folder = os.path.join(
                    folder_path, category
                )

                category_found = True
                break

        # If no category matches, use Other_Files
        if not category_found:

            destination_folder = os.path.join(
                folder_path, "Other_Files"
            )

        # Create destination folder if it does not exist
        os.makedirs(destination_folder, exist_ok=True)

        # Create destination file path
        destination_path = os.path.join(
            destination_folder, file_name
        )

        # Avoid overwriting existing files
        if os.path.exists(destination_path):
            print("Skipped duplicate file:", file_name)
            continue

        # Move file into its category folder
        shutil.move(file_path, destination_path)

        print("Moved:", file_name)

    print("\nFile organization completed successfully!")


# Main program
print("================================")
print("     AUTOMATIC FILE ORGANIZER")
print("================================")

organize_files()

