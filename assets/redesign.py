import os
import re
from bs4 import BeautifulSoup

dir_path = r'c:\Users\USER\Downloads\artwoods-main\artwoods-main'
html_files = [f for f in os.listdir(dir_path) if f.endswith('.html')]

def update_classes(class_str):
    if not class_str: return class_str
    
    # 1. Navbar Glassmorphism
    # Look for the exact nav classes we know exist
    if 'fixed w-full' in class_str and 'bg-white' in class_str:
        class_str = class_str.replace('bg-white', 'backdrop-blur-lg bg-white/80')
        class_str = class_str.replace('dark:bg-gray-900', 'dark:bg-gray-900/80')
        if 'border-b' not in class_str:
            class_str += ' border-b border-gray-200/50 dark:border-gray-800/50'

    # 2. Cards & Grids
    if 'rounded-2xl' in class_str and ('bg-gray-50' in class_str or 'bg-white' in class_str or 'group' in class_str):
        class_str = class_str.replace('rounded-2xl', 'rounded-3xl border border-gray-100 dark:border-gray-800')
        if 'shadow-xl' not in class_str and 'shadow-2xl' not in class_str:
            class_str += ' shadow-[0_8px_30px_rgb(0,0,0,0.04)] hover:shadow-xl'
            
    # Subheadings tracking
    if 'tracking-widest' in class_str and 'uppercase' in class_str:
        class_str = class_str.replace('tracking-widest', 'tracking-[0.2em]')

    # 3. Typography Gradients for highlights
    # Handled separately in the bs4 tag parsing below if it's a span inside an h1/h2
    
    # 4. Buttons
    if ('px-8' in class_str or 'px-4' in class_str or 'px-5' in class_str or 'px-6' in class_str) and ('bg-sandal-600' in class_str or 'border-sandal-600' in class_str):
        if 'rounded-lg' in class_str:
            class_str = class_str.replace('rounded-lg', 'rounded-full')
        if 'rounded-xl' in class_str:
            class_str = class_str.replace('rounded-xl', 'rounded-full')
            
        if 'bg-sandal-600' in class_str and 'shadow-' not in class_str:
            class_str += ' shadow-lg shadow-sandal-500/30 hover:shadow-sandal-500/50'
            
    return class_str

for file in html_files:
    path = os.path.join(dir_path, file)
    with open(path, 'r', encoding='utf-8') as f:
        html_content = f.read()
        
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Update all classes
    for tag in soup.find_all(True):
        if tag.get('class'):
            current_classes = ' '.join(tag['class'])
            new_classes = update_classes(current_classes)
            tag['class'] = new_classes.split()
            
    # Apply text gradients to spans inside h1, h2
    for h_tag in soup.find_all(['h1', 'h2']):
        spans = h_tag.find_all('span')
        for span in spans:
            if span.get('class') and 'text-sandal-600' in span['class']:
                span['class'].remove('text-sandal-600')
                span['class'].extend(['bg-gradient-to-r', 'from-sandal-500', 'to-amber-600', 'bg-clip-text', 'text-transparent'])

    with open(path, 'w', encoding='utf-8') as f:
        f.write(str(soup))

print("Redesign applied successfully!")
