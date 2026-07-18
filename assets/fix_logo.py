import os

dir_path = r'c:\Users\USER\Downloads\artwoods-main\artwoods-main'
html_files = [f for f in os.listdir(dir_path) if f.endswith('.html')]

for file in html_files:
    path = os.path.join(dir_path, file)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We want to replace dark:invert only in the logo image tag.
    # From grep search, it looks like:
    # <img alt="Artisan Logo" class="w-8 h-8 md:w-10 md:h-10 object-contain dark:invert" src="assets/logo"/>
    # <img alt="Crane Logo" class="w-10 h-10 object-contain dark:invert" src="assets/logo"/>
    # <img alt="Logo" class="w-10 h-10 object-contain dark:invert" src="assets/logo"/>
    
    # Let's replace 'dark:invert' with '' where src="assets/logo"
    # To be safe, we can just replace 'dark:invert' with '' if it's within an img tag pointing to assets/logo.
    import re
    
    def remove_invert(match):
        class_attr = match.group(2)
        # remove dark:invert
        new_class_attr = class_attr.replace('dark:invert', '').replace('  ', ' ').strip()
        return f'{match.group(1)}class="{new_class_attr}"{match.group(3)}'
        
    # Regex to match the logo image tags
    content = re.sub(r'(<img[^>]*?)class="([^"]*dark:invert[^"]*)"([^>]*?src="assets/logo"[^>]*>)', remove_invert, content)
    # Also handle if src comes before class
    content = re.sub(r'(<img[^>]*?src="assets/logo"[^>]*?)class="([^"]*dark:invert[^"]*)"([^>]*>)', remove_invert, content)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Removed dark:invert from logo images!")
