import re

with open('src/components/SiteFooter.vue', 'r') as f:
    content = f.read()

# We want to inject the Core Values section right after `<div class="footer-wrapper">`
core_values_html = """    <!-- Our Core Values -->
    <section class="py-24" style="background-color: #ffffff;">
      <v-container style="max-width: 1200px;">
        <div class="text-center mb-16">
          <h2 class="text-h3 font-weight-bold mb-4" style="color: #1A1C29;">Our Core Values</h2>
          <p class="text-h6 font-weight-regular" style="color: #6B7280;">The principles that guide our decisions and define our culture.</p>
        </div>
        
        <v-row>
          <v-col cols="12" sm="6" lg="3" v-for="v in values" :key="v.title">
            <div class="value-card pa-8 text-center h-100">
              <div class="icon-wrapper mx-auto mb-6">
                <v-icon :icon="v.icon" color="#00E5FF" size="32"></v-icon>
              </div>
              <h3 class="text-h5 font-weight-bold mb-4" style="color: #1A1C29;">{{ v.title }}</h3>
              <p style="color: #6B7280; line-height: 1.6; font-size: 0.95rem;">{{ v.desc }}</p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

"""

# Inject Core Values into template
content = content.replace('<div class="footer-wrapper">\n', '<div class="footer-wrapper">\n' + core_values_html)

# Add the script logic
script_content = """<script setup>
const values = [
  { title: 'Innovation', desc: 'We constantly push boundaries to find new and better ways to solve problems.', icon: 'mdi-lightbulb-outline' },
  { title: 'Integrity', desc: 'We believe in transparency, honesty, and ethical business practices.', icon: 'mdi-shield-check-outline' },
  { title: 'Collaboration', desc: 'We work together with our clients as one team to achieve shared goals.', icon: 'mdi-account-group-outline' },
  { title: 'Excellence', desc: 'We are committed to delivering the highest quality in everything we do.', icon: 'mdi-rocket-outline' }
]
</script>"""

content = content.replace("<script setup></script>", script_content)

# Add CSS for value cards
css_content = """<style scoped>
.value-card {
  background: #F8FAFC;
  border-radius: 20px;
  transition: all 0.3s ease;
  box-shadow: 0 4px 20px rgba(0,0,0,0.02);
}
.value-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 30px rgba(0, 229, 255, 0.1);
  background: #ffffff;
}
.icon-wrapper {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  background: rgba(0, 229, 255, 0.05);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}
.value-card:hover .icon-wrapper {
  background: rgba(0, 229, 255, 0.1);
}
"""

content = content.replace("<style scoped>\n", css_content)

# We also need to fix `margin-top: 40px;` on `.join-cta` to `margin-top: 0;` because the white section comes right before it.
content = content.replace('margin-top: 40px;', 'margin-top: 0;')

with open('src/components/SiteFooter.vue', 'w') as f:
    f.write(content)
