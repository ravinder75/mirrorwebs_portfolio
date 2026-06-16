import re

pages = [
    "ServicesPage.vue",
    "IndustriesPage.vue",
    "TechnologiesPage.vue",
    "DiscoverPage.vue",
    "ClientsPage.vue",
    "PortfolioPage.vue",
    "ContactPage.vue"
]

for filename in pages:
    filepath = f"src/pages/{filename}"
    try:
        with open(filepath, "r") as f:
            content = f.read()
        
        # Regex to remove the specific div block containing the image
        # It looks like:
        # <div class="mt-10 mx-auto" style="max-width: 900px; border-radius: 20px; overflow: hidden; border: 1px solid rgba(0,229,255,0.15); box-shadow: 0 20px 40px rgba(0,0,0,0.5);">
        #   <img src="../assets/hero/services.png" class="w-100 d-block" alt="Hero" />
        # </div>
        pattern = r'\s*<div class="mt-10 mx-auto" style="max-width: 900px; border-radius: 20px; overflow: hidden; border: 1px solid rgba\(0,229,255,0\.15\); box-shadow: 0 20px 40px rgba\(0,0,0,0\.5\);">\s*<img src="\.\./assets/hero/[a-z]+\.png" class="w-100 d-block" alt="Hero" />\s*</div>'
        new_content = re.sub(pattern, '', content)
        
        with open(filepath, "w") as f:
            f.write(new_content)
        print(f"Removed image from {filename}")
    except Exception as e:
        print(f"Error processing {filename}: {e}")

