import os
import re

# 1. Update App.vue to import and render SiteFooter globally
with open('src/App.vue', 'r') as f:
    app_content = f.read()

# Add import
if "import SiteFooter" not in app_content:
    app_content = app_content.replace(
        "import { ref } from 'vue'",
        "import { ref } from 'vue'\nimport SiteFooter from './components/SiteFooter.vue'"
    )

# Add component to template below router-view
if "<SiteFooter />" not in app_content:
    app_content = app_content.replace(
        "</router-view>\n    </v-main>",
        "</router-view>\n      <SiteFooter />\n    </v-main>"
    )

with open('src/App.vue', 'w') as f:
    f.write(app_content)

print("Updated App.vue to render SiteFooter globally.")

# 2. Remove local SiteFooter from the 7 product pages
product_dir = 'src/pages/products/'
for filename in os.listdir(product_dir):
    if filename.endswith('.vue'):
        path = os.path.join(product_dir, filename)
        with open(path, 'r') as f:
            content = f.read()
        
        # Remove <SiteFooter /> tag (handles self-closing or regular)
        content = re.sub(r'<\s*SiteFooter\s*/?>', '', content)
        content = re.sub(r'<\s*SiteFooter\s*>.*?</\s*SiteFooter\s*>', '', content, flags=re.DOTALL)
        
        # Remove the import statement
        content = re.sub(r"import\s+SiteFooter\s+from\s+['\"].*?SiteFooter\.vue['\"];?", "", content)
        
        with open(path, 'w') as f:
            f.write(content)
        print(f"Removed local SiteFooter from {filename}")

