
import os
import shutil
import glob

# ==================================
# FUNCTION 1: ORGANIZE FILES
# ==================================

def organize_files():

    folder_path = "Test_Files"

    categories = {
        "Documents": [".pdf", ".txt", ".docx"],
        "Images": [".jpg", ".jpeg", ".png"],
        "Videos": [".mp4", ".mkv"],
        "Archives": [".zip", ".rar"]
    }

    # Create category folders
    for folder in categories:

        folder_location = os.path.join(folder_path, folder)

        os.makedirs(folder_location, exist_ok=True)

    # Move files into categories
    for filename in os.listdir(folder_path):

        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):

            extension = os.path.splitext(filename)[1].lower()

            for folder, extensions in categories.items():

                if extension in extensions:

                    destination = os.path.join(
                        folder_path, folder, filename
                    )

                    shutil.move(file_path, destination)

                    print(filename, "moved to", folder)

                    break

    print("File organization completed!")

# ==================================
# FUNCTION 2: SEARCH FILES
# ==================================


def search_files():

    folder_path = "Test_Files"

    filename = input("Enter file name to search: ")

    search_path = os.path.join(
        folder_path, "**", filename
    )

    results = glob.glob(search_path, recursive=True)

    # Only show files, not folders
    results = [file for file in results if os.path.isfile(file)]

    if results:

        print("\nFile Found!")

        for file in results:
            print("Location:", file)

    else:

        print("File not found!")



# ==================================
# FUNCTION 3: DELETE FILES
# ==================================

def delete_files():

    folder_path = "Test_Files"

    filename = input("Enter file name to delete: ")

    results = []

    # Search file in all folders
    for root, folders, files in os.walk(folder_path):

        for file in files:

            if file == filename:

                results.append(os.path.join(root, file))

    if not results:

        print("File not found!")

        return

    # Display matching files
    print("\nFile Found!")

    for index, file_path in enumerate(results, start=1):

        print(index, file_path)

    # Select file
    if len(results) == 1:

        selected_file = results[0]

    else:

        choice = int(input("Enter file number to delete: "))

        if choice < 1 or choice > len(results):

            print("Invalid selection!")

            return

        selected_file = results[choice - 1]

    # Ask for confirmation
    confirm = input("Are you sure you want to delete this file? (yes/no): ")

    if confirm.lower() == "yes":

        os.remove(selected_file)

        print("File deleted successfully!")

    else:

        print("File deletion cancelled!")


# ==================================
# MAIN MENU
# ==================================

while True:

    print("\n================================")
    print("       PYTHON FILE MANAGER")
    print("================================")

    print("1. Organize Files")
    print("2. Search Files")
    print("3. Delete Files")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":

        organize_files()

    elif choice == "2":

        search_files()

    elif choice == "3":

        delete_files()

    elif choice == "4":

        print("Thank you for using File Manager!")

        break

    else:

        print("Invalid choice! Please try again.")