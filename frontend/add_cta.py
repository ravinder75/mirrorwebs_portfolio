with open('src/components/SiteFooter.vue', 'r') as f:
    content = f.read()

cta_html = """  <div class="footer-wrapper">
    <!-- Join Our Journey CTA -->
    <section class="join-cta py-24 text-center position-relative" style="background-image: url('../assets/join-journey-bg.png'); background-size: cover; background-position: center; border-bottom: 1px solid rgba(255,255,255,0.05); margin-top: 40px;">
      <!-- Dark overlay -->
      <div style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: rgba(7, 9, 26, 0.75);"></div>
      <v-container style="max-width:800px; position:relative; z-index:5;">
        <h2 class="text-h3 font-weight-bold text-white mb-6">Join Our Journey</h2>
        <p class="text-h6 text-grey font-weight-light mb-10" style="line-height: 1.6;">We are always looking for passionate individuals to join our growing team.<br>If you love technology and innovation, we'd love to hear from you.</p>
        <div class="d-flex justify-center gap-4 flex-wrap">
          <v-btn size="x-large" color="#00E5FF" class="text-black font-weight-bold px-8" style="text-transform: none; border-radius: 30px;" @click="$router.push('/contact')">Work With Us</v-btn>
          <v-btn size="x-large" variant="outlined" color="white" class="px-8" style="text-transform: none; border-radius: 30px; backdrop-filter: blur(5px);" @click="$router.push('/contact')">Contact Us</v-btn>
        </div>
      </v-container>
    </section>
"""

# Replace <template> with <template> + cta_html
content = content.replace("<template>\n", "<template>\n" + cta_html)

# Add closing </div> before </template>
content = content.replace("  </footer>\n</template>", "  </footer>\n  </div>\n</template>")

with open('src/components/SiteFooter.vue', 'w') as f:
    f.write(content)

