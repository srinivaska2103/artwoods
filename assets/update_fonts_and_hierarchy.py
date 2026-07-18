import os
import re
from bs4 import BeautifulSoup

dir_path = r'c:\Users\USER\Downloads\artwoods-main\artwoods-main'
html_files = [f for f in os.listdir(dir_path) if f.endswith('.html')]

fonts_html = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
"""

def update_tailwind_config(script_text):
    if 'extend: {' in script_text and 'fontFamily:' not in script_text:
        # inject fontFamily inside extend
        injection = """
                    fontFamily: {
                        sans: ['Outfit', 'sans-serif'],
                        serif: ['Outfit', 'sans-serif'],
                    },"""
        return script_text.replace('extend: {', 'extend: {' + injection)
    return script_text

def get_subheading_text(heading_text):
    h = heading_text.lower()
    if 'contact' in h or 'touch' in h: return "Get In Touch"
    if 'about' in h or 'who' in h: return "Who We Are"
    if 'service' in h or 'what' in h: return "What We Do"
    if 'gallery' in h or 'work' in h or 'project' in h: return "Our Portfolio"
    if 'price' in h or 'plan' in h: return "Pricing Plans"
    if 'book' in h or 'consultation' in h: return "Next Steps"
    if 'quality' in h or 'why' in h or 'choose' in h: return "Why Choose Us"
    if 'team' in h: return "Meet The Artisans"
    if 'testimonial' in h or 'review' in h or 'say' in h: return "Client Stories"
    if 'faq' in h or 'question' in h: return "Common Questions"
    return "Discover More"

for file in html_files:
    path = os.path.join(dir_path, file)
    with open(path, 'r', encoding='utf-8') as f:
        html_content = f.read()
        
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # 1. Add Google Fonts
    head = soup.find('head')
    if head:
        title = head.find('title')
        if title and not soup.find(href=re.compile('fonts.googleapis.com')):
            font_soup = BeautifulSoup(fonts_html, 'html.parser')
            for tag in font_soup:
                title.insert_before(tag)
                title.insert_before('\n    ')
    
    # 2. Update Tailwind Config
    scripts = soup.find_all('script')
    for script in scripts:
        if script.string and 'tailwind.config' in script.string:
            script.string = update_tailwind_config(script.string)

    # 3. Ensure Heading & Subheading in Sections
    sections = soup.find_all('section')
    for section in sections:
        # Find the main heading in this section (usually h2, sometimes h1)
        h2 = section.find('h2')
        if not h2:
            # Maybe it uses h1?
            h2 = section.find('h1')
            
        if h2:
            # Check if there is an h3 or h4 or h5 or h6 anywhere in the section, preferably near h2.
            # We'll just check if the section has *any* h3 or h4.
            subheadings = section.find_all(['h3', 'h4', 'h5', 'h6'])
            
            # If no subheadings exist at all, or if they don't seem like the "section subheading"
            # A typical section subheading is placed right before or after the h2.
            has_section_subheading = False
            for sub in subheadings:
                # If it's a small uppercase text, it's a section subheading
                if sub.get('class') and any('uppercase' in cls for cls in sub.get('class')):
                    has_section_subheading = True
                    break
                # Or if it's placed right before the h2
                prev = h2.find_previous_sibling()
                if prev and prev.name in ['h3', 'h4', 'h5', 'h6', 'span']:
                    has_section_subheading = True
                    break
            
            if not has_section_subheading:
                # Create a new subheading
                sub_text = get_subheading_text(h2.get_text())
                new_h3 = soup.new_tag('h3', attrs={'class': 'text-sandal-600 font-bold uppercase tracking-widest text-sm mb-2'})
                new_h3.string = sub_text
                
                # Insert it right before the h2
                h2.insert_before(new_h3)
                h2.insert_before('\n')

    # Also update font-serif in html body if they use it, but tailwind config handles it.
    
    with open(path, 'w', encoding='utf-8') as f:
        # bs4 sometimes messes up formatting, but 'html.parser' is usually okay.
        # We can write it back as a string. To avoid self-closing tag issues, we use str()
        f.write(str(soup))

print("Font and Hierarchy update completed successfully!")
