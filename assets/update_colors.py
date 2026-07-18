import os
import re

dir_path = r'c:\Users\USER\Downloads\artwoods-main\artwoods-main'
html_files = [f for f in os.listdir(dir_path) if f.endswith('.html')]

# We'll just replace the specific hex codes
replacements = {
    "'#D2B48C'": "'#F59E0B'", # 500
    "'#B8966E'": "'#D97706'", # 600
    "'#A07D54'": "'#B45309'", # 700
    "'#8B5A2B'": "'#92400E'"  # 800
}

for file in html_files:
    path = os.path.join(dir_path, file)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if we need to replace
    for old_color, new_color in replacements.items():
        content = content.replace(old_color, new_color)
        # Also handle potential double quotes just in case
        content = content.replace(old_color.replace("'", '"'), new_color.replace("'", '"'))
        # And uppercase/lowercase hex
        content = content.replace(old_color.lower(), new_color)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Colors updated successfully in all HTML files.")
