import os

pages = {
    "HomePage.vue": """<template>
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
              <div class="stat-item">
                <div class="stat-num">50+</div>
                <div class="stat-label">Projects Delivered</div>
              </div>
              <div class="stat-item">
                <div class="stat-num">20+</div>
                <div class="stat-label">Enterprise Clients</div>
              </div>
            </div>
          </v-col>
          
          <v-col cols="12" lg="6" class="d-none d-lg-flex justify-center align-center">
            <div style="border-radius:24px; overflow:hidden; border:1px solid rgba(0,229,255,0.15); box-shadow:0 30px 60px rgba(0,0,0,0.6); position:relative; z-index:10; width:100%; max-width:550px;">
              <img src="../assets/hero/home.png" class="w-100 d-block" alt="AI Tech Globe" />
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>

<style scoped>
.hero-heading { font-size: clamp(3rem, 6vw, 4.5rem); font-weight: 800; line-height: 1.1; color: white; }
.hero-sub { font-size: 1.1rem; color: rgba(255,255,255,0.7); line-height: 1.6; }
.stat-num { font-size: 2rem; font-weight: 700; color: #00E5FF; }
.stat-label { font-size: 0.85rem; color: rgba(255,255,255,0.5); text-transform: uppercase; letter-spacing: 0.05em; }
</style>""",

    "ServicesPage.vue": """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-purple" style="width:450px;height:450px;top:-100px;right:50px;opacity:0.12"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">What We Do</div>
        <h1 class="section-title glow-text mb-4" style="font-size:clamp(2.2rem,5vw,3.5rem)">Our Services</h1>
        <p class="section-subtitle mw-700 mx-auto">Comprehensive digital solutions designed to accelerate your business growth and innovation.</p>
        
        <div class="mt-10 mx-auto" style="max-width: 900px; border-radius: 20px; overflow: hidden; border: 1px solid rgba(0,229,255,0.15); box-shadow: 0 20px 40px rgba(0,0,0,0.5);">
          <img src="../assets/hero/services.png" class="w-100 d-block" alt="Hero" />
        </div>
      </v-container>
    </section>

    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col v-for="s in services" :key="s.title" cols="12" sm="6" lg="4">
            <div class="glass-card service-card pa-7 h-100">
              <div class="svc-icon-wrap mb-5" :style="{background:s.bg}">
                <v-icon :icon="s.icon" size="28" :color="s.color"></v-icon>
              </div>
              <h3 class="text-white font-weight-bold mb-3" style="font-size:1.2rem">{{ s.title }}</h3>
              <p class="section-subtitle" style="font-size:0.9rem;line-height:1.6">{{ s.desc }}</p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>

<script setup>
const services = [
  { title: 'Custom Software Development', desc: 'Tailored software solutions designed to meet your specific business requirements and challenges.', icon: 'mdi-code-braces', color: '#00E5FF', bg: 'rgba(0,229,255,0.1)' },
  { title: 'AI & Machine Learning', desc: 'Intelligent AI Agents and predictive models to automate workflows and unlock data insights.', icon: 'mdi-brain', color: '#7C4DFF', bg: 'rgba(124,77,255,0.1)' },
  { title: 'Cloud Engineering', desc: 'Scalable cloud architectures and seamless migrations using AWS, Azure, and Google Cloud.', icon: 'mdi-cloud', color: '#FF4081', bg: 'rgba(255,64,129,0.1)' },
  { title: 'Mobile App Development', desc: 'High-performance native and cross-platform mobile applications for iOS and Android.', icon: 'mdi-cellphone', color: '#00B4D8', bg: 'rgba(0,180,216,0.1)' },
  { title: 'Data Analytics', desc: 'Advanced analytics and visualization tools to turn your raw data into actionable business intelligence.', icon: 'mdi-chart-bar', color: '#9C6EFF', bg: 'rgba(156,110,255,0.1)' },
  { title: 'UI/UX Design', desc: 'User-centric interfaces that deliver intuitive and engaging digital experiences.', icon: 'mdi-palette', color: '#00E5FF', bg: 'rgba(0,229,255,0.1)' }
]
</script>

<style scoped>
.service-card { transition: all 0.3s ease; }
.service-card:hover { transform: translateY(-5px); box-shadow: 0 10px 30px rgba(0,229,255,0.1); border-color: rgba(0,229,255,0.3); }
.svc-icon-wrap { width: 56px; height: 56px; border-radius: 12px; display: flex; align-items: center; justify-content: center; }
</style>""",

    "IndustriesPage.vue": """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-blue" style="width:450px;height:450px;top:-100px;right:50px;opacity:0.12"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Sectors We Serve</div>
        <h1 class="section-title glow-text mb-4" style="font-size:clamp(2.2rem,5vw,3.5rem)">Industries</h1>
        <p class="section-subtitle mw-700 mx-auto">Explore how we are driving digital transformation across various sectors.</p>
        
        <div class="mt-10 mx-auto" style="max-width: 900px; border-radius: 20px; overflow: hidden; border: 1px solid rgba(0,229,255,0.15); box-shadow: 0 20px 40px rgba(0,0,0,0.5);">
          <img src="../assets/hero/industries.png" class="w-100 d-block" alt="Hero" />
        </div>
      </v-container>
    </section>
  </div>
</template>""",

    "TechnologiesPage.vue": """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-blue" style="width:450px;height:450px;top:-100px;right:50px;opacity:0.12"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Our Tech Stack</div>
        <h1 class="section-title glow-text mb-4" style="font-size:clamp(2.2rem,5vw,3.5rem)">Technologies</h1>
        <p class="section-subtitle mw-700 mx-auto">We leverage cutting-edge technologies to build robust, scalable solutions.</p>
        
        <div class="mt-10 mx-auto" style="max-width: 900px; border-radius: 20px; overflow: hidden; border: 1px solid rgba(0,229,255,0.15); box-shadow: 0 20px 40px rgba(0,0,0,0.5);">
          <img src="../assets/hero/technologies.png" class="w-100 d-block" alt="Hero" />
        </div>
      </v-container>
    </section>
  </div>
</template>""",

    "DiscoverPage.vue": """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-blue" style="width:450px;height:450px;top:-100px;right:50px;opacity:0.12"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">About Us</div>
        <h1 class="section-title glow-text mb-4" style="font-size:clamp(2.2rem,5vw,3.5rem)">Discover Mirrorwebs</h1>
        <p class="section-subtitle mw-700 mx-auto">We are a team of innovators dedicated to shaping the future of technology.</p>
        
        <div class="mt-10 mx-auto" style="max-width: 900px; border-radius: 20px; overflow: hidden; border: 1px solid rgba(0,229,255,0.15); box-shadow: 0 20px 40px rgba(0,0,0,0.5);">
          <img src="../assets/hero/discover.png" class="w-100 d-block" alt="Hero" />
        </div>
      </v-container>
    </section>
  </div>
</template>""",

    "ClientsPage.vue": """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-blue" style="width:450px;height:450px;top:-100px;right:50px;opacity:0.12"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Trusted Partners</div>
        <h1 class="section-title glow-text mb-4" style="font-size:clamp(2.2rem,5vw,3.5rem)">Our Clients</h1>
        <p class="section-subtitle mw-700 mx-auto">Trusted by leading government and corporate entities.</p>
        
        <div class="mt-10 mx-auto" style="max-width: 900px; border-radius: 20px; overflow: hidden; border: 1px solid rgba(0,229,255,0.15); box-shadow: 0 20px 40px rgba(0,0,0,0.5);">
          <img src="../assets/hero/clients.png" class="w-100 d-block" alt="Hero" />
        </div>
      </v-container>
    </section>
  </div>
</template>""",

    "PortfolioPage.vue": """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-blue" style="width:450px;height:450px;top:-100px;right:50px;opacity:0.12"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Case Studies</div>
        <h1 class="section-title glow-text mb-4" style="font-size:clamp(2.2rem,5vw,3.5rem)">Our Portfolio</h1>
        <p class="section-subtitle mw-700 mx-auto">Showcasing our success stories across Government and Enterprise sectors.</p>
        
        <div class="mt-10 mx-auto" style="max-width: 900px; border-radius: 20px; overflow: hidden; border: 1px solid rgba(0,229,255,0.15); box-shadow: 0 20px 40px rgba(0,0,0,0.5);">
          <img src="../assets/hero/portfolio.png" class="w-100 d-block" alt="Hero" />
        </div>
      </v-container>
    </section>
  </div>
</template>""",

    "ContactPage.vue": """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-blue" style="width:450px;height:450px;top:-100px;right:50px;opacity:0.12"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center">Get In Touch</div>
        <h1 class="section-title glow-text mb-4" style="font-size:clamp(2.2rem,5vw,3.5rem)">Contact Us</h1>
        <p class="section-subtitle mw-700 mx-auto">We'd love to hear from you. Let's start a conversation.</p>
        
        <div class="mt-10 mx-auto" style="max-width: 900px; border-radius: 20px; overflow: hidden; border: 1px solid rgba(0,229,255,0.15); box-shadow: 0 20px 40px rgba(0,0,0,0.5);">
          <img src="../assets/hero/contact.png" class="w-100 d-block" alt="Hero" />
        </div>
      </v-container>
    </section>
  </div>
</template>"""
}

for filename, content in pages.items():
    with open(f"src/pages/{filename}", "w") as f:
        f.write(content)
