<template>
  <div class="discover-page pb-16">
    <!-- HERO SECTION -->
    <section class="page-hero hero-viewport">
      <div class="hero-bg-image" :style="{ backgroundImage: `url(${discoverBg})` }"></div>
      <div class="hero-radial-overlay"></div>
      <div class="hero-grid-perspective"></div>
      
      <!-- Glowing Orbs -->
      <div class="orb orb-blue"></div>
      <div class="orb orb-purple"></div>

      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center mb-3">ABOUT OUR COMPANY</div>
        <h1 class="hero-title text-white mb-6">
          Discover <span class="glow-text text-gradient">Mirrorwebs</span>
        </h1>
        <p class="hero-subtext text-grey mx-auto">
          We are a team of software engineers, AI researchers, and design strategists shaping the next era of enterprise technology.
        </p>
      </v-container>
    </section>

    <!-- CONTENT SECTIONS -->
    <section class="py-16">
      <v-container style="max-width:1000px">
        <!-- About Us -->
        <div class="mb-20">
          <v-row align="center">
            <v-col cols="12" md="5" class="mb-6 mb-md-0">
              <h2 class="text-h3 font-weight-bold text-white mb-4">About Us</h2>
              <div style="width:60px; height:4px; background:linear-gradient(90deg, #00E5FF, #7C4DFF); border-radius:2px;"></div>
              
              <div class="mt-8 rounded-xl overflow-hidden position-relative glass-card pa-2 d-none d-md-block" style="border-color: rgba(0,229,255,0.2);">
                <v-img :src="aboutImg" cover height="280" class="rounded-lg" style="filter: brightness(0.8);"></v-img>
              </div>
            </v-col>
            <v-col cols="12" md="7">
              <p class="text-subtitle-1 text-grey font-weight-light mb-6" style="line-height:1.8;">
                Mirrorwebs is more than just a software development company; we are a collective of passionate technologists, creative thinkers, and strategic problem solvers. Headquartered in Hyderabad, India, we have established ourselves as a trusted partner for businesses seeking to navigate the complexities of the digital age.
              </p>
              <p class="text-subtitle-1 text-grey font-weight-light mb-6" style="line-height:1.8;">
                Our journey began with a simple yet powerful idea: to democratize access to cutting-edge technology. We recognized that while technology was advancing at breakneck speed, many businesses struggled to keep up. We bridge this gap by providing accessible, scalable, and high-impact digital solutions.
              </p>
              <p class="text-subtitle-1 text-grey font-weight-light" style="line-height:1.8;">
                Today, we serve a diverse portfolio of clients, ranging from government agencies and large enterprises to dynamic startups. Our success is built on a foundation of technical excellence, deep industry knowledge, and an unwavering commitment to client satisfaction.
              </p>
            </v-col>
          </v-row>
        </div>

        <!-- Stats Counter Section -->
        <v-row class="mb-20">
          <v-col cols="6" md="3" v-for="stat in stats" :key="stat.label">
            <div class="glass-card stat-card pa-6 text-center h-100 position-relative overflow-hidden">
              <div class="card-gradient-indicator" style="background: linear-gradient(90deg, #00E5FF, #7C4DFF); opacity: 0.15;"></div>
              <div class="stat-number font-weight-black mb-2">{{ stat.value }}</div>
              <div class="text-caption text-grey text-uppercase font-weight-bold" style="letter-spacing:0.1em">{{ stat.label }}</div>
            </div>
          </v-col>
        </v-row>

        <!-- Our Culture -->
        <div class="mb-20">
          <v-row align="center" class="flex-row-reverse">
            <v-col cols="12" md="5" class="mb-6 mb-md-0 text-md-right">
              <h2 class="text-h3 font-weight-bold text-white mb-4">Our Culture</h2>
              <div style="width:60px; height:4px; background:linear-gradient(90deg, #00E5FF, #7C4DFF); border-radius:2px; display:inline-block;"></div>

              <div class="mt-8 rounded-xl overflow-hidden position-relative glass-card pa-2 d-none d-md-block" style="border-color: rgba(124,77,255,0.2);">
                <v-img :src="cultureImg" cover height="280" class="rounded-lg" style="filter: brightness(0.8);"></v-img>
              </div>
            </v-col>
            <v-col cols="12" md="7">
              <p class="text-subtitle-1 text-grey font-weight-light mb-6" style="line-height:1.8;">
                At Mirrorwebs, we believe that great software is built by great people. We have cultivated a culture of continuous learning, collaboration, and innovation. We encourage our team members to challenge the status quo, experiment with new ideas, and take ownership of their work.
              </p>
              <p class="text-subtitle-1 text-grey font-weight-light" style="line-height:1.8;">
                We foster an inclusive environment where diversity is celebrated and every voice is heard. We believe that diverse perspectives lead to better solutions and a more vibrant workplace. Our team is our greatest asset, and we invest heavily in their professional growth and well-being.
              </p>
            </v-col>
          </v-row>
        </div>

        <!-- Vision & Mission -->
        <v-row>
          <v-col cols="12" md="6" class="mb-6">
            <div class="glass-card vision-mission-card pa-8 h-100 position-relative overflow-hidden">
              <div class="card-gradient-indicator" style="background: #00E5FF; opacity: 0.25;"></div>
              <div class="d-flex align-center mb-6">
                <v-icon icon="mdi-eye-outline" color="#00E5FF" size="32" class="mr-4"></v-icon>
                <h3 class="text-h4 font-weight-bold text-white">Our Vision</h3>
              </div>
              <p class="text-grey text-subtitle-1 font-weight-light" style="line-height:1.7;">
                To be the global catalyst for digital innovation, creating a future where businesses of all sizes can harness the full potential of technology to solve humanity's most pressing challenges.
              </p>
            </div>
          </v-col>
          <v-col cols="12" md="6" class="mb-6">
            <div class="glass-card vision-mission-card pa-8 h-100 position-relative overflow-hidden">
              <div class="card-gradient-indicator" style="background: #7C4DFF; opacity: 0.25;"></div>
              <div class="d-flex align-center mb-6">
                <v-icon icon="mdi-bullseye-arrow" color="#7C4DFF" size="32" class="mr-4"></v-icon>
                <h3 class="text-h4 font-weight-bold text-white">Our Mission</h3>
              </div>
              <p class="text-grey text-subtitle-1 font-weight-light" style="line-height:1.7;">
                To empower organizations with robust, scalable, and intuitive digital solutions. We are committed to delivering excellence through agile methodologies, continuous learning, and a customer-centric approach.
              </p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>

<script setup>
import discoverBg from '../assets/hero/discover.png'
import aboutImg from '../assets/projects/construction_erp.png'
import cultureImg from '../assets/projects/enterprise_hrms.png'

const stats = [
  { value: '50+', label: 'Projects Completed' },
  { value: '98%', label: 'Client Satisfaction' },
  { value: '10+', label: 'Years Experience' },
  { value: '40+', label: 'Tech Experts' }
]
</script>

<style scoped>
.discover-page {
  background: #07091a;
  min-height: 100vh;
}
.hero-viewport {
  min-height: 50vh;
  position: relative;
  overflow: hidden;
  background: #07091A;
  display: flex;
  align-items: center;
}
.hero-radial-overlay {
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: radial-gradient(circle at 50% 50%, rgba(0,229,255,0.04) 0%, rgba(7,9,26,1) 75%);
}
.hero-grid-perspective {
  position: absolute;
  top: 0; left: 0; width: 100%; height: 100%;
  background-image: linear-gradient(rgba(0, 229, 255, 0.02) 1px, transparent 1px), linear-gradient(90deg, rgba(0, 229, 255, 0.02) 1px, transparent 1px);
  background-size: 60px 60px;
  perspective: 800px;
  transform-origin: 50% 100%;
  transform: rotateX(55deg) scale(2);
  opacity: 0.25;
}
.hero-title {
  font-size: clamp(3rem, 6vw, 4.5rem);
  font-weight: 900;
  line-height: 1.1;
  letter-spacing: -0.02em;
}
.hero-subtext {
  font-size: 1.2rem;
  max-width: 600px;
  line-height: 1.7;
  font-weight: 300;
  color: rgba(255,255,255,0.7);
}

/* Orbs */
.orb {
  border-radius: 50%;
  position: absolute;
  filter: blur(120px);
}
.orb-blue {
  width: 500px;
  height: 500px;
  top: -150px;
  left: -50px;
  opacity: 0.15;
  background: #00E5FF;
}
.orb-purple {
  width: 600px;
  height: 600px;
  bottom: -200px;
  right: -100px;
  opacity: 0.12;
  background: #7C4DFF;
}

/* Stat Card */
.stat-card {
  border: 1px solid rgba(255,255,255,0.04);
  background: rgba(255,255,255,0.01);
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.stat-card:hover {
  border-color: rgba(255, 255, 255, 0.1);
  transform: translateY(-5px);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4);
}
.stat-number {
  font-size: clamp(2rem, 4vw, 3rem);
  background: linear-gradient(135deg, #00E5FF 0%, #7C4DFF 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

/* Vision/Mission Cards */
.vision-mission-card {
  border: 1px solid rgba(255,255,255,0.04);
  background: rgba(255,255,255,0.01);
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.vision-mission-card:hover {
  transform: translateY(-5px);
  border-color: rgba(255,255,255,0.1);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4);
}
.card-gradient-indicator {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  transition: opacity 0.3s ease;
}
</style>