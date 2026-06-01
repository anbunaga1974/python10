import os
import zipfile
def zip_folder(folder_name, zip_name):
    with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(folder_name):
            for file in files:
                file_path = os.path.join(root, file)
                zipf.write(file_path)
    print("Folder zipped successfully.")
    print("ZIP saved at:", os.path.abspath(zip_name))
def unzip_folder(zip_name, extract_folder):
    with zipfile.ZipFile(zip_name, "r") as zipf:
        zipf.extractall(extract_folder)
    print("Files extracted successfully.")
folder = input("Enter folder name to zip: ")
zip_file = input("Enter ZIP file name: ")
zip_folder(folder, zip_file)
extract_folder = "Restored_Folder"
unzip_folder(zip_file, extract_folder)
