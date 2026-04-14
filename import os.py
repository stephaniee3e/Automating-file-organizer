import os
import shutil

def organize_folder(folder_path):
    file_types = {
        'Images':['.jpg', '.jpeg','.png', '.gif'],
        'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
        'Videos': ['.mp4', '.avi', '.mkv'],
        'Audios': ['.mp3', '.wav'],
        'Scripts': ['.py', '.js', '.md'],
        'Config':['.ini'],
        'Applications': ['.exe']
    }

    print(f"📂 Organizing files in: {folder_path}\n")

    files_moved = 0

    