import os
import shutil
import logging

logging.basicConfig(
    filename="file_operations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def rename_files(folder_path):
    try:
        files = os.listdir(folder_path)

        for index, file in enumerate(files, start=1):
            old_path = os.path.join(folder_path, file)

            if os.path.isfile(old_path):
                extension = os.path.splitext(file)[1]
                new_name = f"file_{index}{extension}"
                new_path = os.path.join(folder_path, new_name)

                os.rename(old_path, new_path)

                print(f"Renamed: {file} -> {new_name}")
                logging.info(f"Renamed {file} to {new_name}")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))


def sort_files(folder_path):
    try:
        files = os.listdir(folder_path)

        for file in files:
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):
                extension = os.path.splitext(file)[1][1:]

                if extension:
                    destination_folder = os.path.join(folder_path, extension)

                    if not os.path.exists(destination_folder):
                        os.makedirs(destination_folder)

                    shutil.move(
                        file_path,
                        os.path.join(destination_folder, file)
                    )

                    print(f"Moved {file} to {extension} folder")
                    logging.info(f"Moved {file} to {extension} folder")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))


def delete_empty_files(folder_path):
    try:
        files = os.listdir(folder_path)

        for file in files:
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):
                if os.path.getsize(file_path) == 0:
                    os.remove(file_path)

                    print(f"Deleted empty file: {file}")
                    logging.info(f"Deleted empty file: {file}")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))


def main():
    folder_path = input("Enter folder path: ")

    print("\n===== Python Automation Script =====")
    print("1. Rename Files")
    print("2. Sort Files")
    print("3. Delete Empty Files")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        rename_files(folder_path)

    elif choice == "2":
        sort_files(folder_path)

    elif choice == "3":
        delete_empty_files(folder_path)

    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()