<template>
  <div class="services-page pb-16">
    <!-- HERO SECTION -->
    <section class="page-hero hero-viewport position-relative">
      <!-- Background Image -->
      <div class="position-absolute" style="top:0; left:0; width:100%; height:100%; z-index:0; filter: contrast(1.2);">
        <v-img :src="heroImg" cover height="100%" style="opacity: 0.15; mix-blend-mode: luminosity;"></v-img>
      </div>
      
      <div class="hero-radial-overlay" style="z-index:1;"></div>
      <div class="hero-grid-perspective" style="z-index:2;"></div>
      
      <!-- Glowing Orbs -->
      <div class="orb orb-blue"></div>
      <div class="orb orb-purple"></div>

      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center mb-3">OUR CAPABILITIES</div>
        <h1 class="hero-title text-white mb-6">
          Engineered <span class="glow-text text-gradient">Services</span>
        </h1>
        <p class="hero-subtext text-grey mx-auto">
          From custom cloud setups to advanced edge-AI solutions, we design scalable digital systems that power enterprise growth.
        </p>
      </v-container>
    </section>

    <!-- SERVICES GRID -->
    <section class="py-16">
      <v-container style="max-width:1200px">
        <v-row class="g-6">
          <v-col v-for="s in services" :key="s.title" cols="12" md="6" lg="4" class="mb-6">
            <div class="glass-card service-card pa-8 h-100 d-flex flex-column justify-space-between position-relative overflow-hidden" :style="{ '--glow-color': s.color }">
              <div class="card-gradient-indicator" :style="{ background: 'linear-gradient(90deg, ' + s.color + ', transparent)' }"></div>
              <div>
                <div class="d-flex align-center mb-6">
                  <div class="srv-icon-wrap mr-4" :style="{ background: s.bg, border: '1px solid ' + s.color + '20' }">
                    <v-icon :icon="s.icon" :color="s.color" size="28"></v-icon>
                  </div>
                  <h3 class="text-h6 text-white font-weight-bold">{{ s.title }}</h3>
                </div>
                <p class="text-grey mb-6" style="line-height:1.6; font-size:0.95rem;">{{ s.desc }}</p>
              </div>
              <div>
                <div class="d-flex flex-wrap gap-2 mb-6">
                  <v-chip v-for="tag in s.tags" :key="tag" class="custom-chip" size="small">{{ tag }}</v-chip>
                </div>
                <v-btn variant="text" color="#00E5FF" class="px-0 font-weight-bold" style="text-transform:none;" @click="$router.push('/contact')">
                  Get a Quote <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon>
                </v-btn>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- METHODOLOGY FLOW -->
    <section class="py-24" style="background: rgba(0,0,0,0.3); border-top: 1px solid rgba(255,255,255,0.05); border-bottom: 1px solid rgba(255,255,255,0.05);">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <div class="section-label justify-center mb-3">PROVEN PROCESS</div>
          <h2 class="text-h3 font-weight-bold text-white mb-4">How We Work</h2>
          <p class="text-grey text-h6 font-weight-light">Our agile, engineering-first methodology ensures flawless lifecycle execution.</p>
        </div>

        <div class="timeline-wrapper">
          <v-row class="position-relative">
            <!-- Connecting line for desktop -->
            <div class="timeline-line d-none d-lg-block"></div>
            
            <v-col cols="12" sm="6" lg="3" v-for="step in steps" :key="step.num" class="mb-8 position-relative z-10 timeline-col">
              <div class="text-center px-4">
                <div class="step-num-circle mx-auto mb-6">
                  <span class="step-num text-h4 font-weight-black">{{ step.num }}</span>
                  <div class="step-pulse"></div>
                </div>
                <h4 class="text-h5 text-white font-weight-bold mb-3">{{ step.title }}</h4>
                <p class="text-grey" style="line-height:1.6; font-size:0.95rem;">{{ step.desc }}</p>
              </div>
            </v-col>
          </v-row>
        </div>
      </v-container>
    </section>
  </div>
</template>

<script setup>
import heroImg from '../assets/projects/construction_erp.png'

const services = [
  { title: 'Web Development', desc: 'Custom web applications built with modern technologies like Vue.js, React, and Node.js for scalability and performance.', tags: ['SPA & PWA Development', 'E-commerce Solutions', 'CMS Development'], icon: 'mdi-xml', color: '#00E5FF', bg: 'rgba(0, 229, 255, 0.08)' },
  { title: 'Mobile Development', desc: 'Native and cross-platform mobile apps that deliver exceptional user experiences on iOS and Android devices.', tags: ['iOS & Android Apps', 'Flutter & React Native', 'Enterprise Mobility'], icon: 'mdi-cellphone', color: '#7C4DFF', bg: 'rgba(124, 77, 255, 0.08)' },
  { title: 'Product Development', desc: 'End-to-end product engineering from ideation and prototyping to full-scale development and launch.', tags: ['MVP Development', 'SaaS Products', 'Product Modernization'], icon: 'mdi-cube-outline', color: '#FF1744', bg: 'rgba(255, 23, 68, 0.08)' },
  { title: 'Software Testing', desc: 'Ensuring flawless performance with comprehensive automated and manual testing strategies.', tags: ['Automated Testing', 'Performance Testing', 'Security Testing'], icon: 'mdi-bug-play-outline', color: '#00E676', bg: 'rgba(0, 230, 118, 0.08)' },
  { title: 'Managed Services', desc: 'Proactive IT infrastructure management and support to ensure your business operations never stop.', tags: ['24/7 Support', 'Infrastructure Management', 'Cloud Maintenance'], icon: 'mdi-face-agent', color: '#FF9100', bg: 'rgba(255, 145, 0, 0.08)' },
  { title: 'Cognitive Technologies', desc: 'Leveraging Artificial Intelligence and Machine Learning to automate processes and drive intelligent decisions.', tags: ['Machine Learning', 'Natural Language Processing', 'Computer Vision'], icon: 'mdi-brain', color: '#00E5FF', bg: 'rgba(0, 229, 255, 0.08)' },
  { title: 'Internet of Things', desc: 'Connecting devices, sensors, and data to create smart ecosystems that improve efficiency and control.', tags: ['Industrial IoT', 'Smart Home Solutions', 'IoT Analytics'], icon: 'mdi-router-wireless', color: '#7C4DFF', bg: 'rgba(124, 77, 255, 0.08)' },
  { title: 'Embedded Systems', desc: 'Designing and developing reliable embedded software and firmware for specialized hardware applications.', tags: ['Firmware Development', 'RTOS', 'Microcontroller Programming'], icon: 'mdi-memory', color: '#FF1744', bg: 'rgba(255, 23, 68, 0.08)' },
  { title: 'Cloud Computing', desc: 'Scalable cloud solutions including migration, architecture design, and serverless computing.', tags: ['AWS/Azure/GCP', 'Cloud Migration', 'Serverless Architecture'], icon: 'mdi-cloud', color: '#00E676', bg: 'rgba(0, 230, 118, 0.08)' },
  { title: 'UI/UX Design', desc: 'Crafting intuitive and engaging user interfaces that provide seamless digital experiences.', tags: ['User Research', 'Wireframing & Prototyping', 'Visual Design'], icon: 'mdi-palette', color: '#FF9100', bg: 'rgba(255, 145, 0, 0.08)' },
  { title: 'Cyber Security', desc: 'Protecting your digital assets with advanced security assessments, penetration testing, and compliance audits.', tags: ['Vulnerability Assessment', 'Penetration Testing', 'Security Audits'], icon: 'mdi-shield-lock', color: '#00E5FF', bg: 'rgba(0, 229, 255, 0.08)' },
  { title: 'Data Analytics', desc: 'Transforming raw data into actionable insights with advanced analytics and visualization tools.', tags: ['Big Data Analytics', 'Business Intelligence', 'Predictive Modeling'], icon: 'mdi-chart-bar', color: '#7C4DFF', bg: 'rgba(124, 77, 255, 0.08)' }
]
const steps = [
  { num: '01', title: 'Discovery', desc: 'We analyze your requirements and business goals.' },
  { num: '02', title: 'Design', desc: 'We create intuitive designs and architectural plans.' },
  { num: '03', title: 'Development', desc: 'We build your solution using agile methodologies.' },
  { num: '04', title: 'Delivery', desc: 'We deploy, test, and support your application.' }
]
</script>

<style scoped>
.services-page {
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
  right: -50px;
  opacity: 0.15;
  background: #00E5FF;
}
.orb-purple {
  width: 600px;
  height: 600px;
  bottom: -200px;
  left: -100px;
  opacity: 0.12;
  background: #7C4DFF;
}

/* Service Cards */
.srv-icon-wrap {
  width: 56px;
  height: 56px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.service-card {
  border: 1px solid rgba(255,255,255,0.04);
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
  background: rgba(255,255,255,0.01);
  cursor: pointer;
}
.service-card:hover {
  border-color: var(--glow-color);
  transform: translateY(-5px);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4), 0 0 40px calc(var(--glow-color) + '33');
  background: rgba(255,255,255,0.03);
}
.card-gradient-indicator {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  opacity: 0.15;
  transition: opacity 0.3s ease;
}
.service-card:hover .card-gradient-indicator {
  opacity: 1;
}

.custom-chip {
  background: rgba(255,255,255,0.02) !important;
  border: 1px solid rgba(255,255,255,0.08) !important;
  color: rgba(255,255,255,0.7) !important;
  font-size: 0.75rem !important;
}

.gap-2 { gap: 8px; }

/* Timeline steps */
.timeline-wrapper {
  position: relative;
}
.timeline-line {
  position: absolute;
  top: 36px;
  left: 12.5%;
  right: 12.5%;
  height: 2px;
  background: linear-gradient(90deg, rgba(0, 229, 255, 0) 0%, rgba(0, 229, 255, 0.3) 20%, rgba(124, 77, 255, 0.3) 80%, rgba(124, 77, 255, 0) 100%);
  z-index: 1;
}
.step-num-circle {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  background: #0D1127;
  border: 2px solid rgba(0, 229, 255, 0.3);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  transition: all 0.3s ease;
}
.step-num {
  background: linear-gradient(135deg, #00E5FF, #7C4DFF);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}
.step-pulse {
  position: absolute;
  inset: -6px;
  border-radius: 50%;
  border: 1px solid rgba(0, 229, 255, 0.1);
  animation: pulse 2s infinite;
}
@keyframes pulse {
  0% { transform: scale(1); opacity: 1; }
  100% { transform: scale(1.2); opacity: 0; }
}

.timeline-col:hover .step-num-circle {
  border-color: #00E5FF;
  transform: scale(1.08);
  box-shadow: 0 0 20px rgba(0, 229, 255, 0.2);
}
</style>