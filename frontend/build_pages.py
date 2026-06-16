import os

pages = {}

pages["HomePage.vue"] = """<template>
  <div class="home-page">
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-blue" style="width:500px;height:500px;top:-100px;right:-100px;opacity:0.18"></div>
      <div class="orb orb-purple" style="width:600px;height:600px;bottom:-200px;left:-150px;opacity:0.15"></div>
      
      <v-container class="hero-content" style="max-width:1200px;position:relative;z-index:10">
        <v-row align="center" style="min-height:calc(100vh - 72px)">
          <v-col cols="12" lg="6" class="py-16">
            <div class="section-label mb-6">Next-Gen Software Engineering</div>
            <h1 class="hero-heading mb-5">
              Product<br>
              <span class="glow-text">Development</span>
            </h1>
            <p class="hero-sub mb-10">
              End-to-end product engineering from ideation to launch and beyond.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="x-large" class="btn-primary px-8" height="54" @click="$router.push('/services')">
                <v-icon icon="mdi-rocket-launch" class="mr-2" size="20"></v-icon>
                Explore Services
              </v-btn>
              <v-btn size="x-large" class="btn-outline px-8" height="54" @click="$router.push('/contact')">
                Contact Us
              </v-btn>
            </div>
            <div class="d-flex flex-wrap gap-8 mt-14">
              <div class="stat-item"><div class="stat-num">50+</div><div class="stat-label">Projects Delivered</div></div>
              <div class="stat-item"><div class="stat-num">20+</div><div class="stat-label">Enterprise Clients</div></div>
            </div>
          </v-col>
          <v-col cols="12" lg="6" class="d-none d-lg-flex justify-center align-center">
            <div class="mockup-stage">
              <div class="float-card phone-card" style="top:0;left:40px;animation-delay:0s">
                <div class="phone-screen">
                  <div class="phone-header"><div class="phone-dot"></div><div class="phone-bar" style="width:60%"></div></div>
                  <div class="phone-chart">
                    <svg width="100%" height="70" viewBox="0 0 160 70">
                      <polyline points="0,60 30,40 60,50 90,20 120,35 160,10" fill="none" stroke="#00E5FF" stroke-width="2" opacity="0.8"/>
                    </svg>
                  </div>
                </div>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
    <section class="py-24 about-section">
      <v-container style="max-width:1200px">
        <h2 class="section-title text-center mb-10 glow-text">Why Mirrorwebs?</h2>
        <v-row>
          <v-col cols="12" md="4"><div class="glass-card pa-6 text-center"><v-icon icon="mdi-speedometer" size="40" color="primary" class="mb-4"></v-icon><h3>Fast Delivery</h3><p>Accelerate your time to market.</p></div></v-col>
          <v-col cols="12" md="4"><div class="glass-card pa-6 text-center"><v-icon icon="mdi-shield-check" size="40" color="secondary" class="mb-4"></v-icon><h3>High Security</h3><p>Enterprise-grade security standards.</p></div></v-col>
          <v-col cols="12" md="4"><div class="glass-card pa-6 text-center"><v-icon icon="mdi-brain" size="40" color="purple" class="mb-4"></v-icon><h3>AI-Powered</h3><p>Smart integrations for the future.</p></div></v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>
<script setup></script>
<style scoped>
.hero-heading { font-size: clamp(3rem, 6vw, 4.5rem); font-weight: 800; line-height: 1.1; color: white; }
.hero-sub { font-size: 1.1rem; color: rgba(255,255,255,0.7); line-height: 1.6; }
.stat-num { font-size: 2rem; font-weight: 700; color: #00E5FF; }
.stat-label { font-size: 0.85rem; color: rgba(255,255,255,0.5); text-transform: uppercase; letter-spacing: 0.05em; }
</style>"""

pages["ServicesPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">What We Do</div>
        <h1 class="section-title glow-text mb-4">Our Services</h1>
        <p class="section-subtitle mw-700 mx-auto">Comprehensive digital solutions designed to accelerate your business growth.</p>
      </v-container>
    </section>
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col v-for="s in services" :key="s.title" cols="12" sm="6" lg="4">
            <div class="glass-card service-card pa-7 h-100">
              <v-icon :icon="s.icon" size="36" color="primary" class="mb-4"></v-icon>
              <h3 class="text-white font-weight-bold mb-3">{{ s.title }}</h3>
              <p class="section-subtitle">{{ s.desc }}</p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const services = [
  { title: 'Custom Software', desc: 'Tailored software solutions for complex challenges.', icon: 'mdi-code-braces' },
  { title: 'AI & ML', desc: 'Intelligent AI Agents and predictive models.', icon: 'mdi-brain' },
  { title: 'Cloud Engineering', desc: 'Scalable cloud architectures.', icon: 'mdi-cloud' },
  { title: 'Mobile Apps', desc: 'High-performance cross-platform apps.', icon: 'mdi-cellphone' },
  { title: 'Data Analytics', desc: 'Advanced analytics and visualizations.', icon: 'mdi-chart-bar' },
  { title: 'UI/UX Design', desc: 'User-centric stunning interfaces.', icon: 'mdi-palette' }
]
</script>"""

pages["IndustriesPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Sectors We Serve</div>
        <h1 class="section-title glow-text mb-4">Industries</h1>
        <p class="section-subtitle mw-700 mx-auto">Driving digital transformation across various sectors.</p>
      </v-container>
    </section>
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col v-for="i in industries" :key="i.name" cols="12" md="6">
            <div class="glass-card pa-8 d-flex align-center gap-6 h-100">
              <v-icon :icon="i.icon" size="48" color="secondary"></v-icon>
              <div>
                <h3 class="text-white text-h5 mb-2">{{ i.name }}</h3>
                <p class="text-grey">{{ i.desc }}</p>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const industries = [
  { name: 'Government', icon: 'mdi-bank', desc: 'Secure and scalable solutions for public sector initiatives.' },
  { name: 'Healthcare', icon: 'mdi-hospital-building', desc: 'Compliance-ready patient management systems.' },
  { name: 'Finance', icon: 'mdi-finance', desc: 'Fintech solutions, blockchain, and secure transactions.' },
  { name: 'Retail', icon: 'mdi-shopping', desc: 'E-commerce platforms and automated inventory systems.' }
]
</script>"""

pages["TechnologiesPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Our Tech Stack</div>
        <h1 class="section-title glow-text mb-4">Technologies</h1>
        <p class="section-subtitle mw-700 mx-auto">We leverage cutting-edge frameworks.</p>
      </v-container>
    </section>
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col cols="12" md="6" v-for="t in tech" :key="t.cat">
            <div class="glass-card pa-8 h-100">
              <h3 class="text-primary mb-4">{{ t.cat }}</h3>
              <v-chip-group column>
                <v-chip v-for="i in t.items" :key="i" color="white" variant="outlined">{{ i }}</v-chip>
              </v-chip-group>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const tech = [
  { cat: 'Frontend', items: ['Vue.js', 'React', 'Angular', 'Vuetify', 'Tailwind'] },
  { cat: 'Backend', items: ['Node.js', 'Python', 'FastAPI', 'Java', 'Go'] },
  { cat: 'Database', items: ['PostgreSQL', 'MongoDB', 'Redis', 'Elasticsearch'] },
  { cat: 'Cloud & DevOps', items: ['AWS', 'Docker', 'Kubernetes', 'CI/CD'] }
]
</script>"""

pages["DiscoverPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">About Us</div>
        <h1 class="section-title glow-text mb-4">Discover Mirrorwebs</h1>
        <p class="section-subtitle mw-700 mx-auto">A team of innovators shaping the future of technology.</p>
      </v-container>
    </section>
    <section class="py-20">
      <v-container style="max-width:800px" class="text-center">
        <h2 class="text-h4 text-white mb-6">Our Mission</h2>
        <p class="text-h6 text-grey font-weight-light line-height-1-8">
          To empower businesses globally by delivering state-of-the-art software solutions that drive efficiency, growth, and unparalleled user experiences.
        </p>
      </v-container>
    </section>
  </div>
</template>"""

pages["ClientsPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Trusted Partners</div>
        <h1 class="section-title glow-text mb-4">Our Clients</h1>
        <p class="section-subtitle mw-700 mx-auto">Trusted by leading government and corporate entities.</p>
      </v-container>
    </section>
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row justify="center">
          <v-col cols="12" sm="6" md="3" v-for="i in 8" :key="i">
            <div class="glass-card pa-6 text-center d-flex align-center justify-center" style="height:120px">
              <v-icon icon="mdi-domain" size="48" color="grey-darken-1"></v-icon>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>"""

pages["PortfolioPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Case Studies</div>
        <h1 class="section-title glow-text mb-4">Our Portfolio</h1>
        <p class="section-subtitle mw-700 mx-auto">Showcasing our success stories.</p>
      </v-container>
    </section>
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col cols="12" md="6" v-for="i in 4" :key="i">
            <div class="glass-card pa-8 h-100">
              <div class="text-overline text-primary mb-2">Project 0{{ i }}</div>
              <h3 class="text-h5 text-white mb-4">Enterprise Automation Platform</h3>
              <p class="text-grey mb-6">A comprehensive system that streamlined operations and reduced manual overhead by 40%.</p>
              <v-btn variant="text" color="primary">Read Case Study <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon></v-btn>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>"""

pages["ContactPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Get In Touch</div>
        <h1 class="section-title glow-text mb-4">Contact Us</h1>
        <p class="section-subtitle mw-700 mx-auto">We'd love to hear from you. Let's start a conversation.</p>
      </v-container>
    </section>
    
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row class="gap-row">
          <v-col cols="12" lg="5">
            <h2 class="text-h3 font-weight-bold text-white mb-6">Let's build something <span class="text-primary">great together</span></h2>
            <p class="text-grey mb-10">Whether you have a specific project in mind or just want to explore possibilities, our team is ready to help.</p>
            
            <div class="d-flex align-center gap-4 mb-6">
              <v-icon icon="mdi-map-marker" color="primary" size="32"></v-icon>
              <div>
                <div class="text-white font-weight-bold">Our Office</div>
                <div class="text-grey">Hyderabad, India</div>
              </div>
            </div>
            
            <div class="d-flex align-center gap-4 mb-6">
              <v-icon icon="mdi-phone" color="primary" size="32"></v-icon>
              <div>
                <div class="text-white font-weight-bold">Call Us</div>
                <div class="text-grey">+91 9848090537</div>
                <div class="text-grey">+91 9848090537</div>
              </div>
            </div>
            
            <div class="d-flex align-center gap-4">
              <v-icon icon="mdi-email" color="primary" size="32"></v-icon>
              <div>
                <div class="text-white font-weight-bold">Email Us</div>
                <div class="text-grey">hello@mirrorwebs.com</div>
              </div>
            </div>
          </v-col>
          
          <v-col cols="12" lg="7">
            <div class="glass-card pa-8 pa-md-12">
              <h3 class="text-h5 text-white font-weight-bold mb-6">Send us a message</h3>
              <v-form @submit.prevent="submitForm">
                <v-row>
                  <v-col cols="12" md="6">
                    <v-text-field label="First Name" variant="outlined" bg-color="rgba(255,255,255,0.03)" color="primary"></v-text-field>
                  </v-col>
                  <v-col cols="12" md="6">
                    <v-text-field label="Last Name" variant="outlined" bg-color="rgba(255,255,255,0.03)" color="primary"></v-text-field>
                  </v-col>
                  <v-col cols="12">
                    <v-text-field label="Email Address" variant="outlined" bg-color="rgba(255,255,255,0.03)" color="primary"></v-text-field>
                  </v-col>
                  <v-col cols="12">
                    <v-textarea label="Your Message" rows="4" variant="outlined" bg-color="rgba(255,255,255,0.03)" color="primary"></v-textarea>
                  </v-col>
                  <v-col cols="12">
                    <v-btn block size="x-large" color="primary" class="font-weight-bold text-black mt-2">Send Message</v-btn>
                  </v-col>
                </v-row>
              </v-form>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const submitForm = () => {
  alert('Thank you for reaching out! We will get back to you soon.')
}
</script>"""

for filename, content in pages.items():
    with open(f"src/pages/{filename}", "w") as f:
        f.write(content)
