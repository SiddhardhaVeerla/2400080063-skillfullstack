import os
import re

# Directory to scan
root_dir = "c:/Users/Asus/Downloads/2400080063-skillfullstack-main/2400080063-skillfullstack-main"
# Files or extensions to skip (e.g. binaries)
skip_exts = {".class", ".jar", ".png", ".jpg", ".zip", ".lock_info"}

def modify_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        return
    
    new_content = content
    # Replace the ID
    new_content = new_content.replace('2400080063', '2400080063')
    
    # Replace names
    new_content = re.sub(r'siddhardha', 'siddhardha', new_content, flags=re.IGNORECASE)
    new_content = re.sub(r'siddhardha', 'siddhardha', new_content, flags=re.IGNORECASE)
    new_content = re.sub(r'siddhardha@klu\.in', 'siddhardha@klu.in', new_content, flags=re.IGNORECASE)
    new_content = re.sub(r'siddhardha@gmail\.com', 'siddhardha@gmail.com', new_content, flags=re.IGNORECASE)
    
    # Replace passwords
    new_content = new_content.replace('spring.datasource.password=Siddu1234@', 'spring.datasource.password=Siddu1234@')
    new_content = new_content.replace('spring.datasource.password=siddhardha@123', 'spring.datasource.password=Siddu1234@')
    new_content = new_content.replace('spring.datasource.password=\tsiddhardha@123', 'spring.datasource.password=Siddu1234@')
    new_content = new_content.replace('spring.datasource.username=root', 'spring.datasource.username=root')
    
    # Some empty password fields
    new_content = re.sub(r'spring.datasource.password=\s*\n', 'spring.datasource.password=Siddu1234@\n', new_content)
    
    if content != new_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Modified: {filepath}")

for root, _, files in os.walk(root_dir):
    for filename in files:
        ext = os.path.splitext(filename)[1]
        if ext in skip_exts:
            continue
        # Also skip .git folders if any
        if '.git' in root.split(os.sep):
            continue
        filepath = os.path.join(root, filename)
        modify_file(filepath)
