import os

dir_path = r'c:\Users\USER\Downloads\artwoods-main\artwoods-main'
html_files = [f for f in os.listdir(dir_path) if f.endswith('.html')]

replacements = {
    "Book!": "Contact Us",
    "Book Free Consultation": "Discuss Your Project",
    "Book a Free Consultation": "Discuss Your Project",
    "Book a Consultation": "Discuss Your Project",
    "Book a Design Consultation": "Discuss Your Project",
    "Get Free Design Consultation": "Discuss Your Project",
    "Schedule a Consultation": "Discuss Your Project",
    
    "Get a Quote": "Inquire Now",
    "Request a Quote": "Inquire Now",
    "Get a Custom Quote": "Inquire Now",
    "Get Free Quote": "Inquire Now",
    "Request a Free Quote": "Request Pricing",
    "Request a Custom Quote": "Request Pricing",
    "Get Instant Quote": "Inquire Now",
    
    # Optional: also update Book Consultation in the title
    "Book Consultation | Artisan Woodworks": "Contact Us | Artisan Woodworks",
    "Book Your Consultation": "Get in Touch With Us"
}

for file in html_files:
    path = os.path.join(dir_path, file)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for old_cta, new_cta in replacements.items():
        content = content.replace(f">{old_cta}<", f">{new_cta}<")
        # Handle cases where there might be spaces or it's not immediately surrounded by tags
        # Safest way without regex is direct replace if they are exact matches
        content = content.replace(old_cta, new_cta)
        
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("CTAs updated successfully!")
