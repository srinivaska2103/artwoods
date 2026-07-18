import os
import re

dir_path = r'c:\Users\USER\Downloads\artwoods-main\artwoods-main'

# Find all html files
html_files = [f for f in os.listdir(dir_path) if f.endswith('.html')]

standard_padding = 'px-4 md:px-6 lg:px-8'

# Regex to find padding classes
# This matches padding classes like px-4, px-6, md:px-6, lg:px-10, sm:px-6, xl:px-12, etc.
padding_pattern = re.compile(r'\b(sm:|md:|lg:|xl:|2xl:)?px-\d+\b')

def update_padding(class_str):
    if 'px-' not in class_str:
        return class_str
    # Remove all horizontal padding classes
    new_class_str = padding_pattern.sub('', class_str)
    # Add the standard padding
    # clean up extra spaces
    new_class_str = re.sub(r'\s+', ' ', new_class_str).strip()
    return new_class_str + ' ' + standard_padding

def replace_in_tag(match):
    tag_start = match.group(1)
    class_str = match.group(2)
    tag_end = match.group(3)
    
    new_class_str = update_padding(class_str)
    return f'{tag_start}class="{new_class_str}"{tag_end}'

for file in html_files:
    path = os.path.join(dir_path, file)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We want to replace padding only in main structural tags
    # <nav... class="...">, <section... class="...">, <footer... class="...">, <header... class="...">
    # and <div class="... container ..."> or max-w-
    
    # Let's target any class="..." attribute that contains 'px-' and is on a block-level container.
    # To be safe, we will just use regex to target: 
    # 1. <nav 2. <section 3. <footer 4. <header
    # 5. <div ... container ...> 
    
    # Actually, a simpler and safer way is to just find specific padding strings and replace them globally,
    # because standardizing padding across the *entire website* means any container using px- should probably use the standard.
    # Wait, buttons also use px- (e.g., px-4 py-2). We don't want to change button padding!
    
    # So targeting by specific structural classes or tags is better.
    
    # Regex to match <section ... class="...">
    content = re.sub(r'(<section[^>]*?)class="([^"]*)"([^>]*>)', replace_in_tag, content)
    
    # nav
    content = re.sub(r'(<nav[^>]*?)class="([^"]*)"([^>]*>)', replace_in_tag, content)
    
    # footer
    content = re.sub(r'(<footer[^>]*?)class="([^"]*)"([^>]*>)', replace_in_tag, content)
    
    # header
    content = re.sub(r'(<header[^>]*?)class="([^"]*)"([^>]*>)', replace_in_tag, content)
    
    # div with container or max-w-
    def div_replace(match):
        class_str = match.group(2)
        if 'container' in class_str or 'max-w-' in class_str:
            return replace_in_tag(match)
        return match.group(0)
        
    content = re.sub(r'(<div[^>]*?)class="([^"]*)"([^>]*>)', div_replace, content)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
        
print("Padding updated successfully!")
