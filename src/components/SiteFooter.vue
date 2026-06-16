<template>
  <div class="footer-wrapper">
    <!-- Our Core Values -->
    <section class="py-24 core-values-section">
      <div class="values-grid-overlay"></div>
      <v-container style="max-width: 1200px; position: relative; z-index: 5;">
        <div class="text-center mb-16">
          <div class="section-label justify-center mb-3">ORGANIZATIONAL PILLARS</div>
          <h2 class="text-h3 font-weight-bold mb-4 text-white">Our <span class="glow-text text-gradient">Core Values</span></h2>
          <p class="text-h6 font-weight-light text-grey">The principles that guide our decisions and define our culture.</p>
        </div>
        
        <v-row>
          <v-col cols="12" sm="6" lg="3" v-for="v in values" :key="v.title">
            <div class="value-card pa-8 text-center h-100 position-relative overflow-hidden" :style="{ '--hover-color': v.color }">
              <div class="card-glow-indicator" :style="{ background: v.color }"></div>
              <div class="icon-wrapper mx-auto mb-6" :style="{ background: v.bg, border: '1px solid ' + v.color + '20' }">
                <v-icon :icon="v.icon" :color="v.color" size="32"></v-icon>
              </div>
              <h3 class="text-h5 font-weight-bold mb-4 text-white">{{ v.title }}</h3>
              <p class="text-grey mb-0" style="line-height: 1.6; font-size: 0.95rem;">{{ v.desc }}</p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- Footer Call to Action -->
    <section class="py-16 text-center position-relative overflow-hidden" style="border-top: 1px solid rgba(255,255,255,0.03);">
      <div class="position-absolute" style="top:0; left:0; width:100%; height:100%; background: linear-gradient(180deg, #07091A 0%, rgba(0,229,255,0.03) 50%, #07091A 100%); pointer-events: none;"></div>
      <v-container style="position:relative; z-index:5; max-width: 800px;">
        <h2 class="text-h3 font-weight-bold text-white mb-6">Ready to Build the <span style="color: #00E5FF; text-shadow: 0 0 20px rgba(0,229,255,0.5);">Future?</span></h2>
        <p class="text-grey mb-10 text-subtitle-1" style="line-height: 1.8;">
          Partner with our engineering teams to accelerate your digital transformation and deploy scalable, high-performance systems. Let's discuss your architecture.
        </p>
        <v-btn color="#00E5FF" size="x-large" class="font-weight-bold px-10 text-black" style="border-radius: 8px; text-transform: none;" @click="$router.push('/contact')">
          Start Your Project <v-icon icon="mdi-rocket-launch" class="ml-2"></v-icon>
        </v-btn>
      </v-container>
    </section>

  <footer class="site-footer pt-16 pb-8">
    <v-container style="max-width:1200px">
      <v-row class="mb-12">
        <!-- Brand -->
        <v-col cols="12" md="4" class="pr-md-8">
          <div class="d-flex align-center mb-4">
            <svg width="36" height="36" viewBox="0 0 36 36" fill="none" class="mr-2">
              <rect width="36" height="36" rx="8" fill="url(#fLogoG)"/>
              <path d="M8 18L18 8L28 18L18 28L8 18Z" fill="white" opacity="0.9"/>
              <path d="M13 18L18 13L23 18L18 23L13 18Z" fill="url(#fLogoG2)"/>
              <defs>
                <linearGradient id="fLogoG" x1="0" y1="0" x2="36" y2="36">
                  <stop offset="0%" stop-color="#00E5FF"/>
                  <stop offset="100%" stop-color="#7C4DFF"/>
                </linearGradient>
                <linearGradient id="fLogoG2" x1="0" y1="0" x2="36" y2="36">
                  <stop offset="0%" stop-color="#00E5FF"/>
                  <stop offset="100%" stop-color="#7C4DFF"/>
                </linearGradient>
              </defs>
            </svg>
            <span class="logo-text">Mirror<span class="text-cyan">webs</span></span>
          </div>
          <p class="footer-desc mb-6">
            Delivering excellence in digital transformation, AI, IoT, and software solutions. We build the future.
          </p>
          <a href="https://www.linkedin.com/company/mirrorwebs/" target="_blank" class="social-btn">
            <v-icon icon="mdi-linkedin" size="18"></v-icon>
            LinkedIn
          </a>
        </v-col>

        <!-- Contact -->
        <v-col cols="12" sm="6" md="3">
          <h4 class="footer-heading mb-4">Contact</h4>
          <div class="footer-contact-item">
            <v-icon icon="mdi-map-marker" size="16" color="primary" class="mr-2"></v-icon>
            <span>H.no.3-127/39/2, Manikanta Nagar,<br>Boduppal, Hyderabad,<br>Telangana, India, 500092</span>
          </div>
          <div class="footer-contact-item mt-3">
            <v-icon icon="mdi-email" size="16" color="primary" class="mr-2"></v-icon>
            <a href="mailto:mirrorwebs@gmail.com" class="footer-link">mirrorwebs@gmail.com</a>
          </div>
          <div class="footer-contact-item mt-3">
            <v-icon icon="mdi-phone" size="16" color="primary" class="mr-2"></v-icon>
            <div>
              <a href="tel:+918977111142" class="footer-link d-block">+91 8977111142</a>
              <a href="tel:+919848090537" class="footer-link d-block">+91 9848090537</a>
            </div>
          </div>
        </v-col>

        <!-- Links -->
        <v-col cols="12" sm="6" md="2">
          <h4 class="footer-heading mb-4">Links</h4>
          <router-link to="/services" class="footer-nav-link">Services</router-link>
          <router-link to="/portfolio" class="footer-nav-link">Portfolio</router-link>
          <router-link to="/contact" class="footer-nav-link">Contact</router-link>
          <router-link to="/discover" class="footer-nav-link">About</router-link>
          <router-link to="/industries" class="footer-nav-link">Industries</router-link>
        </v-col>

        <!-- Social -->
        <v-col cols="12" sm="6" md="3">
          <h4 class="footer-heading mb-4">Social</h4>
          <a href="https://www.linkedin.com/company/mirrorwebs/" target="_blank" class="footer-nav-link">
            <v-icon icon="mdi-linkedin" size="16" class="mr-2" color="primary"></v-icon>LinkedIn
          </a>
        </v-col>
      </v-row>

      <div class="footer-divider"></div>
      <div class="d-flex flex-column flex-sm-row align-center justify-space-between mt-6 gap-2">
        <span class="footer-copy">© 2026 Mirrorwebs Pvt Ltd. All rights reserved.</span>
        <span class="footer-copy">Built with ❤️ in Hyderabad</span>
      </div>
    </v-container>
  </footer>
  </div>
</template>

<script setup>
const values = [
  { title: 'Innovation', desc: 'We constantly push boundaries to find new and better ways to solve problems.', icon: 'mdi-lightbulb-outline', color: '#00E5FF', bg: 'rgba(0, 229, 255, 0.08)' },
  { title: 'Integrity', desc: 'We believe in transparency, honesty, and ethical business practices.', icon: 'mdi-shield-check-outline', color: '#7C4DFF', bg: 'rgba(124, 77, 255, 0.08)' },
  { title: 'Collaboration', desc: 'We work together with our clients as one team to achieve shared goals.', icon: 'mdi-account-group-outline', color: '#00E676', bg: 'rgba(0, 230, 118, 0.08)' },
  { title: 'Excellence', desc: 'We are committed to delivering the highest quality in everything we do.', icon: 'mdi-rocket-outline', color: '#FF1744', bg: 'rgba(255, 23, 68, 0.08)' }
]
</script>

<style scoped>
.core-values-section {
  background-color: #07091a;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  position: relative;
  overflow: hidden;
}
.values-grid-overlay {
  position: absolute;
  top: 0; left: 0; width: 100%; height: 100%;
  background-image: linear-gradient(rgba(0, 229, 255, 0.01) 1px, transparent 1px), linear-gradient(90deg, rgba(0, 229, 255, 0.01) 1px, transparent 1px);
  background-size: 60px 60px;
  opacity: 0.5;
}
.value-card {
  border-radius: 20px;
  background: rgba(255, 255, 255, 0.01);
  border: 1px solid rgba(255, 255, 255, 0.04);
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
  cursor: pointer;
}
.value-card:hover {
  transform: translateY(-5px);
  border-color: rgba(255, 255, 255, 0.1);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4), 0 0 25px var(--hover-color)15;
  background: rgba(255, 255, 255, 0.02);
}
.card-glow-indicator {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  opacity: 0.15;
  transition: opacity 0.3s ease;
}
.value-card:hover .card-glow-indicator {
  opacity: 1;
}
.icon-wrapper {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}
.value-card:hover .icon-wrapper {
  transform: scale(1.05);
}
.footer-desc { color: rgba(255,255,255,0.45); font-size: 0.88rem; line-height: 1.7; }
.footer-heading { color: white; font-size: 0.82rem; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; }
.footer-contact-item { display: flex; align-items: flex-start; color: rgba(255,255,255,0.5); font-size: 0.85rem; line-height: 1.5; }
.footer-link { color: rgba(255,255,255,0.55); text-decoration: none; transition: color 0.2s; }
.footer-link:hover { color: #00E5FF; }
.footer-nav-link { display: flex; align-items: center; text-decoration: none; color: rgba(255,255,255,0.45); font-size: 0.88rem; margin-bottom: 10px; transition: color 0.2s; }
.footer-nav-link:hover { color: #00E5FF; }
.footer-divider { height: 1px; background: rgba(255,255,255,0.06); }
.footer-copy { color: rgba(255,255,255,0.3); font-size: 0.8rem; }
.social-btn {
  display: inline-flex; align-items: center; gap: 8px;
  background: rgba(0,119,181,0.15); border: 1px solid rgba(0,119,181,0.3);
  color: #5CB8FF; text-decoration: none; padding: 8px 16px; border-radius: 8px;
  font-size: 0.85rem; font-weight: 600; transition: all 0.2s;
}
.social-btn:hover { background: rgba(0,119,181,0.25); }
.gap-2 { gap: 8px; }
</style>
