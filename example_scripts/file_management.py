# File and Directory Management Script
import os
import shutil
import datetime

def create_backup_folder():
    """Create a backup folder with timestamp"""
    backup_folder = f"backup_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
    os.makedirs(backup_folder, exist_ok=True)
    print(f"Created backup folder: {backup_folder}")
    return backup_folder

def list_large_files(directory=".", size_mb=100):
    """List files larger than specified size in MB"""
    print(f"\nFiles larger than {size_mb}MB in {directory}:")
    print("-" * 60)
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                file_size = os.path.getsize(file_path)
                size_mb_actual = file_size / (1024 * 1024)
                
                if size_mb_actual > size_mb:
                    print(f"{file_path}: {size_mb_actual:.2f} MB")
            except (OSError, FileNotFoundError):
                continue

def clean_temp_files():
    """Clean temporary files"""
    temp_extensions = ['.tmp', '.temp', '.log', '.bak']
    cleaned_files = []
    
    for root, dirs, files in os.walk("."):
        for file in files:
            if any(file.lower().endswith(ext) for ext in temp_extensions):
                file_path = os.path.join(root, file)
                try:
                    os.remove(file_path)
                    cleaned_files.append(file_path)
                except (OSError, FileNotFoundError):
                    continue
    
    print(f"\nCleaned {len(cleaned_files)} temporary files:")
    for file in cleaned_files[:10]:  # Show first 10
        print(f"  {file}")
    if len(cleaned_files) > 10:
        print(f"  ... and {len(cleaned_files) - 10} more")

def main():
    print("FILE AND DIRECTORY MANAGEMENT SCRIPT")
    print("=" * 50)
    
    # Get current directory info
    current_dir = os.getcwd()
    print(f"Current Directory: {current_dir}")
    
    # Count files and directories
    file_count = 0
    dir_count = 0
    total_size = 0
    
    for root, dirs, files in os.walk(current_dir):
        dir_count += len(dirs)
        for file in files:
            file_count += 1
            try:
                file_path = os.path.join(root, file)
                total_size += os.path.getsize(file_path)
            except (OSError, FileNotFoundError):
                continue
    
    print(f"Total Files: {file_count}")
    print(f"Total Directories: {dir_count}")
    print(f"Total Size: {total_size / (1024**3):.2f} GB")
    
    # Create backup folder
    backup_folder = create_backup_folder()
    
    # List large files
    list_large_files(".", 50)  # Files larger than 50MB
    
    # Clean temporary files (commented out for safety)
    # clean_temp_files()
    
    print(f"\nScript completed at {datetime.datetime.now()}")

if __name__ == "__main__":
    main()
