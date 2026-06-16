import re

with open('src/pages/DiscoverPage.vue', 'r') as f:
    content = f.read()

# The core values section starts with `<div class="mb-16">` and `<h2>Our Core Values</h2>`
# and ends right before `</v-container>`. I will just use regex to remove it.
pattern = r'<div class="mb-16">\s*<h2 class="text-h3 font-weight-bold text-white mb-8 text-center">Our Core Values</h2>.*?</div>\s*</div>'
content = re.sub(pattern, '', content, flags=re.DOTALL)

with open('src/pages/DiscoverPage.vue', 'w') as f:
    f.write(content)

