import re

with open("src/components/SiteFooter.vue", "r") as f:
    content = f.read()

content = re.sub(r'Hello@mirrorwebs\.com', 'mirrorwebs@gmail.com', content, flags=re.IGNORECASE)
content = re.sub(r'\+91 9848090537', '+91 8977111142', content)
content = re.sub(r'\+91 91234 56789', '+91 8977111142', content)

# ensure 2026 Mirrorwebs Pvt Ltd
content = re.sub(r'© 2024 Mirrorwebs', '© 2026 Mirrorwebs Pvt Ltd', content)

with open("src/components/SiteFooter.vue", "w") as f:
    f.write(content)
