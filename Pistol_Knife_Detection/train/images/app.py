import os
from pathlib import Path
 
def rename_images():
    # Get the current directory
    folder_path = Path(r"C:\Users\Admin\Desktop\My_Project\Pistol_Knife_Detection\train\images")
   
    # Get all image files
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif')
    image_files = [f for f in folder_path.iterdir() if f.suffix.lower() in image_extensions]
   
    # Sort files to ensure consistent ordering
    image_files.sort()
   
    # Rename files
    for index, file in enumerate(image_files, start=0):
        # Get the file extension
        extension = file.suffix
        # Create new filename
        new_name = f"{index}{extension}"
       
        try:
            file.rename(folder_path / new_name)
            print(f"Renamed {file.name} to {new_name}")
        except Exception as e:
            print(f"Error renaming {file.name}: {e}")
 
if __name__ == "__main__":
    rename_images()