import os
import shutil
# 5) OS File Manager
#    - Ask user for a directory path.
#    - Automatically:
#         - Create a folder "backup" inside it if not exists.
#         - Copy all .txt files into "backup".
#         - Print summary: how many files copied.
#    - If directory invalid, retry until correct.

def os_file_manager():
    while True:
        dir_path = input("Enter Directory Path: ").strip()
        if os.path.isdir(dir_path):
            break
        print("Invalid directory. Please try again.")

    backup_path = f"{dir_path}/backup"
    if not os.path.exists(backup_path):
        os.makedirs(backup_path)

    txt_files = []

    for f in os.listdir(dir_path):
        if f.endswith(".txt") and os.path.isfile(f"{dir_path}/{f}"):
            txt_files.append(f)

    for f in txt_files:
        shutil.copy2(f"{dir_path}/{f}", backup_path)
if __name__ == "__main__":
    os_file_manager()