<template>
  <div class="tech-page pb-16">
    <!-- HERO SECTION -->
    <section class="page-hero hero-viewport">
      <div class="hero-bg-image" :style="{ backgroundImage: `url(${technologiesBg})` }"></div>
      <div class="hero-radial-overlay"></div>
      <div class="hero-grid-perspective"></div>
      
      <!-- Glowing Orbs -->
      <div class="orb orb-blue"></div>
      <div class="orb orb-purple"></div>

      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center mb-3">ENGINEERING DNA</div>
        <h1 class="hero-title text-white mb-6">
          Our <span class="glow-text text-gradient">Tech Stack</span>
        </h1>
        <p class="hero-subtext text-grey mx-auto">
          We leverage the world's most stable, scalable, and high-performance technologies to engineer futuristic digital platforms.
        </p>
      </v-container>
    </section>

    <!-- TECH STACK DETAILS -->
    <section class="py-16">
      <v-container style="max-width:1200px">
        <v-row class="g-6">
          <v-col cols="12" md="6" v-for="cat in techCategories" :key="cat.name" class="mb-6">
            <div class="glass-card tech-cat-card pa-8 h-100 position-relative overflow-hidden">
              <div class="card-gradient-indicator" :style="{ background: 'linear-gradient(90deg, ' + cat.color + ', transparent)' }"></div>
              
              <div class="d-flex align-center mb-8 pb-4" style="border-bottom: 1px solid rgba(255,255,255,0.06);">
                <div class="cat-icon-wrap mr-4" :style="{ background: cat.bg }">
                  <v-icon :icon="cat.icon" :color="cat.color" size="28"></v-icon>
                </div>
                <div>
                  <h2 class="text-h5 text-white font-weight-bold">{{ cat.name }}</h2>
                  <p class="text-caption text-grey mb-0">{{ cat.subtitle }}</p>
                </div>
              </div>

              <v-row>
                <v-col cols="12" sm="6" v-for="tech in cat.techs" :key="tech.name" class="py-2">
                  <div class="tech-item-card d-flex align-center pa-4">
                    <div class="tech-icon-circle mr-3" :style="{ border: '1px solid ' + tech.color + '25' }">
                      <v-icon :icon="tech.icon" :color="tech.color" size="24"></v-icon>
                    </div>
                    <div>
                      <div class="tech-name text-white font-weight-bold">{{ tech.name }}</div>
                      <div class="tech-desc text-caption text-grey">{{ tech.level }}</div>
                    </div>
                  </div>
                </v-col>
              </v-row>
            </div>
          </v-col>
        </v-row>

        <!-- CTA PANEL -->
        <div class="cta-panel text-center pa-12 mt-16 position-relative overflow-hidden">
          <div class="cta-glow"></div>
          <h2 class="text-h4 font-weight-bold text-white mb-4 position-relative z-10">Need a specialized tech stack?</h2>
          <p class="text-subtitle-1 text-grey mb-8 max-w-600 mx-auto position-relative z-10">
            Our engineers are experts in system architecture, microservices, and multi-cloud environments. We adapt to your business needs and constraints.
          </p>
          <v-btn size="large" class="btn-primary px-8 position-relative z-10" height="50" @click="$router.push('/contact')">
            Consult Our Architects <v-icon icon="mdi-account-supervisor-outline" class="ml-2"></v-icon>
          </v-btn>
        </div>
      </v-container>
    </section>
  </div>
</template>

<script setup>
import technologiesBg from '../assets/hero/technologies.png'
const techCategories = [
  {
    name: 'Frontend & Mobile',
    subtitle: 'User Interfaces & Client Applications',
    icon: 'mdi-monitor-cellphone',
    color: '#00E5FF',
    bg: 'rgba(0, 229, 255, 0.1)',
    techs: [
      { name: 'Vue.js', icon: 'mdi-vuejs', color: '#42b883', level: 'Core Framework' },
      { name: 'React', icon: 'mdi-react', color: '#61dafb', level: 'Interactive SPAs' },
      { name: 'Angular', icon: 'mdi-angular', color: '#dd0031', level: 'Enterprise Apps' },
      { name: 'Flutter', icon: 'mdi-android', color: '#02569B', level: 'Cross-platform Mobile' },
      { name: 'TypeScript', icon: 'mdi-language-typescript', color: '#3178c6', level: 'Typed JavaScript' }
    ]
  },
  {
    name: 'Backend & API',
    subtitle: 'Services, Business Logic & Workflows',
    icon: 'mdi-server-network',
    color: '#7C4DFF',
    bg: 'rgba(124, 77, 255, 0.1)',
    techs: [
      { name: 'Node.js', icon: 'mdi-nodejs', color: '#68a063', level: 'Fast Event-driven' },
      { name: 'Python', icon: 'mdi-language-python', color: '#3776ab', level: 'AI & Data Services' },
      { name: 'Java', icon: 'mdi-language-java', color: '#f89820', level: 'Robust Enterprise' },
      { name: 'Go', icon: 'mdi-google', color: '#00acd7', level: 'High-perf microservices' },
      { name: 'GraphQL', icon: 'mdi-graphql', color: '#e535ab', level: 'Flexible Query API' }
    ]
  },
  {
    name: 'Cloud & DevOps',
    subtitle: 'Automation, Infrastructure & Orchestration',
    icon: 'mdi-cloud-upload-outline',
    color: '#00E676',
    bg: 'rgba(0, 230, 118, 0.1)',
    techs: [
      { name: 'AWS', icon: 'mdi-aws', color: '#ff9900', level: 'Cloud Provider' },
      { name: 'Google Cloud', icon: 'mdi-google-cloud', color: '#4285f4', level: 'Container Compute' },
      { name: 'Docker', icon: 'mdi-docker', color: '#0db7ed', level: 'App Containerization' },
      { name: 'Kubernetes', icon: 'mdi-kubernetes', color: '#326ce5', level: 'Scale Orchestration' }
    ]
  },
  {
    name: 'Data & Artificial Intelligence',
    subtitle: 'Databases, Machine Learning & Analytics',
    icon: 'mdi-brain',
    color: '#FF1744',
    bg: 'rgba(255, 23, 68, 0.1)',
    techs: [
      { name: 'MongoDB', icon: 'mdi-leaf', color: '#4db33d', level: 'NoSQL Document DB' },
      { name: 'PostgreSQL', icon: 'mdi-database', color: '#336791', level: 'Relational DB' },
      { name: 'Redis', icon: 'mdi-flash', color: '#dc382d', level: 'Memory Cache / Store' },
      { name: 'TensorFlow', icon: 'mdi-chart-bell-curve', color: '#ff6f00', level: 'Machine Learning Models' }
    ]
  }
]
</script>

<style scoped>
.tech-page {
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

/* Tech Category Cards */
.tech-cat-card {
  border: 1px solid rgba(255, 255, 255, 0.04);
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
  background: rgba(255,255,255,0.01);
}
.tech-cat-card:hover {
  transform: translateY(-5px);
  border-color: rgba(255, 255, 255, 0.1);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4);
}
.card-gradient-indicator {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  opacity: 0.2;
  transition: opacity 0.3s ease;
}
.tech-cat-card:hover .card-gradient-indicator {
  opacity: 1;
}

.cat-icon-wrap {
  width: 56px;
  height: 56px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid rgba(255,255,255,0.05);
}

.tech-item-card {
  background: rgba(255, 255, 255, 0.02);
  border: 1px solid rgba(255, 255, 255, 0.04);
  border-radius: 12px;
  transition: all 0.25s cubic-bezier(0.25, 0.8, 0.25, 1);
  cursor: pointer;
}
.tech-item-card:hover {
  background: rgba(255, 255, 255, 0.04);
  border-color: rgba(0, 229, 255, 0.2);
  transform: translateY(-2px);
  box-shadow: 0 6px 15px rgba(0, 229, 255, 0.05);
}
.tech-icon-circle {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.03);
  display: flex;
  align-items: center;
  justify-content: center;
}

.cta-panel {
  background: linear-gradient(135deg, rgba(124, 77, 255, 0.05) 0%, rgba(0, 229, 255, 0.03) 100%);
  border: 1.5px solid rgba(255, 255, 255, 0.06);
  border-radius: 24px;
}
.cta-glow {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 250px;
  height: 250px;
  background: radial-gradient(circle, rgba(0, 229, 255, 0.08) 0%, transparent 70%);
  pointer-events: none;
}
.max-w-600 {
  max-width: 600px;
}
</style>