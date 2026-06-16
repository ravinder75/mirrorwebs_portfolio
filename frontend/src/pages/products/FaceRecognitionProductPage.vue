<template>
  <div class="product-page">
    <!-- HERO SECTION -->
    <section class="page-hero">
      <div class="page-hero-bg" :style="{ backgroundImage: `url(${dashboardImg})`, backgroundSize: 'cover', backgroundPosition: 'center', opacity: '0.12' }"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-purple" style="width:500px;height:500px;top:-100px;right:-100px;opacity:0.18"></div>
      <div class="orb orb-blue" style="width:600px;height:600px;bottom:-200px;left:-150px;opacity:0.15"></div>

      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16">
        <v-row align="center">
          <v-col cols="12" lg="6">
            <div class="section-label">AI & Surveillance Product</div>
            <h1 class="hero-title text-white mb-4">
              Real-time<br>
              <span class="glow-text-purple">Face Recognition</span>
            </h1>
            <p class="section-subtitle mb-8" style="font-size:1.1rem; max-width: 500px;">
              Premium edge AI biometric matching pipeline featuring InsightFace feature vectors and low-latency local execution.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="large" class="btn-purple px-8" height="48" @click="scrollToDemo">
                Launch Live Demo
              </v-btn>
              <v-btn size="large" class="btn-outline px-8" height="48" @click="$router.push('/contact')">
                Request Integration
              </v-btn>
            </div>
          </v-col>
          <v-col cols="12" lg="6" class="d-none d-lg-block">
            <div class="hero-image-wrap">
              <img :src="dashboardImg" class="hero-product-img" alt="Face Recognition Dashboard" />
              <div class="glowing-border-overlay"></div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- LIVE DEMO INTERACTIVE SECTION -->
    <section id="demo-section" class="py-24" style="background: rgba(255,255,255,0.015);">
      <v-container style="max-width:1100px">
        <div class="text-center mb-12">
          <div class="section-label justify-center">Interactive Experience</div>
          <h2 class="section-title text-white glow-text-purple mb-3" style="font-size:2.2rem">Biometric Simulator</h2>
          <p class="section-subtitle max-w-600 mx-auto">Click "Scan Next Subject" to simulate camera feeds matching personnel database profiles in sub-100ms.</p>
        </div>

        <v-row justify="center">
          <v-col cols="12" md="7">
            <div class="glass-card demo-feed-card pa-4 relative overflow-hidden">
              <div class="video-simulation-wrap">
                <!-- SVG Face Mesh overlay -->
                <svg class="surveillance-overlay" viewBox="0 0 400 240">
                  <path d="M 10,30 L 10,10 L 30,10" fill="none" stroke="#7C4DFF" stroke-width="2" />
                  <path d="M 390,30 L 390,10 L 370,10" fill="none" stroke="#7C4DFF" stroke-width="2" />
                  <path d="M 10,210 L 10,230 L 30,230" fill="none" stroke="#7C4DFF" stroke-width="2" />
                  <path d="M 390,210 L 390,230 L 370,230" fill="none" stroke="#7C4DFF" stroke-width="2" />
                  
                  <g v-if="activeSubject">
                    <!-- Face Mesh Dots (Simulated) -->
                    <circle v-for="d in activeSubject.meshDots" :key="d.id" :cx="d.x" :cy="d.y" r="1.5" fill="#00E5FF" opacity="0.8" />
                    <!-- Connecting lines -->
                    <path :d="activeSubject.meshPath" fill="none" stroke="rgba(0,229,255,0.2)" stroke-width="0.8" />
                    
                    <!-- Bounding Box -->
                    <rect :x="activeSubject.boxX" :y="activeSubject.boxY" :width="activeSubject.boxW" :height="activeSubject.boxH" fill="none" stroke="#7C4DFF" stroke-width="2" />
                    
                    <!-- Identity Tag -->
                    <rect :x="activeSubject.boxX" :y="activeSubject.boxY - 20" width="100" height="20" fill="#7C4DFF" />
                    <text :x="activeSubject.boxX + 6" :y="activeSubject.boxY - 6" fill="white" font-size="9" font-weight="800" font-family="monospace">
                      {{ activeSubject.name }}
                    </text>
                  </g>

                  <!-- Status Overlay -->
                  <text x="20" y="30" fill="rgba(255,255,255,0.7)" font-size="10" font-family="monospace">SYSTEM: STABLE</text>
                  <text x="310" y="30" fill="#7C4DFF" font-size="9" font-weight="bold" font-family="monospace">LIVENESS: PASS</text>
                </svg>
                <img :src="activeSubject ? activeSubject.img : ''" class="demo-video-placeholder" />
                <div class="simulation-shutter-overlay" :class="{ triggered: isShutterActive }"></div>
              </div>

              <div class="d-flex justify-space-between align-center mt-4 px-2">
                <v-btn class="btn-purple" @click="triggerNextSubject" :loading="isProcessing">
                  Scan Next Subject
                  <v-icon icon="mdi-chevron-right" class="ml-1"></v-icon>
                </v-btn>
                <div class="text-caption text-grey">Match logs update on trigger.</div>
              </div>
            </div>
          </v-col>

          <v-col cols="12" md="5">
            <div class="glass-card pa-6 h-100 d-flex flex-column">
              <h3 class="text-white font-weight-bold mb-4" style="font-size: 1.15rem;">Biometric Metadata</h3>
              
              <div v-if="activeSubject" class="d-flex flex-column gap-3 flex-grow-1">
                <div class="meta-row">
                  <span class="meta-label">Subject ID:</span>
                  <span class="meta-value text-purple font-weight-black font-family-monospace" style="font-size:1.1rem">{{ activeSubject.id }}</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Identity Match:</span>
                  <span class="meta-value">{{ activeSubject.name }}</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Match Vector score:</span>
                  <span class="meta-value text-success font-weight-bold">{{ activeSubject.vectorScore }}% (Cosine)</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Access Level:</span>
                  <span class="meta-value text-capitalize">{{ activeSubject.accessLevel }}</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Access Status:</span>
                  <span class="meta-value">
                    <span v-if="activeSubject.accessGranted" class="text-success font-weight-bold">
                      <v-icon icon="mdi-check-circle" color="success" size="16" class="mr-1"></v-icon>
                      ACCESS GRANTED
                    </span>
                    <span v-else class="text-error font-weight-bold">
                      <v-icon icon="mdi-alert" color="error" size="16" class="mr-1"></v-icon>
                      RESTRICTED ENTRY
                    </span>
                  </span>
                </div>

                <div class="log-terminal pa-3 mt-4 flex-grow-1">
                  <div class="log-title font-weight-bold text-caption text-grey mb-2">BIOMETRIC RUN LOGS:</div>
                  <div class="log-content text-caption font-family-monospace">
                    <div class="text-grey">[01:00:01] Frame grabbed: size 1920x1080</div>
                    <div class="text-purple">[01:00:02] InsightFace matching vector indices...</div>
                    <div class="text-cyan">[01:00:03] Cosine similarity: {{ activeSubject.cosVal }}</div>
                    <div class="text-success">[01:00:04] Match found in database in 42ms.</div>
                    <div class="text-white font-weight-bold">[01:00:04] GRANTED: {{ activeSubject.name }}</div>
                  </div>
                </div>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- CORE TECHNOLOGY ARCHITECTURE -->
    <section class="py-24">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <div class="section-label justify-center">Deep Biometrics Pipeline</div>
          <h2 class="section-title text-white glow-text-purple mb-4" style="font-size:2.3rem">Core Architecture</h2>
          <p class="section-subtitle max-w-600 mx-auto">Engineered to support thousands of parallel biometric streams with sub-100ms end-to-end processing speeds.</p>
        </div>

        <v-row>
          <v-col cols="12" md="4" v-for="step in techSteps" :key="step.title">
            <div class="glass-card pa-6 text-center h-100 flex-column justify-space-between d-flex">
              <div>
                <div class="tech-icon-circle purple-theme mb-5 mx-auto" :style="{ background: step.glow }">
                  <v-icon :icon="step.icon" color="secondary" size="28"></v-icon>
                </div>
                <h3 class="text-white font-weight-bold mb-3" style="font-size:1.1rem">{{ step.title }}</h3>
                <p class="section-subtitle text-body-2" style="line-height:1.6">{{ step.desc }}</p>
              </div>
              <div class="tech-chip-list mt-6 d-flex flex-wrap gap-2 justify-center">
                <span v-for="t in step.tags" :key="t" class="tech-subtag">{{ t }}</span>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <section class="py-16 text-center" style="border-top:1px solid rgba(255,255,255,0.06)">
      <v-container style="max-width:800px">
        <h2 class="text-white font-weight-bold mb-4" style="font-size:1.8rem">Ready to implement biometric scaling?</h2>
        <p class="section-subtitle mb-8">Discuss deployment options for access control gates, security cameras, and HR entry integration.</p>
        <v-btn size="x-large" class="btn-purple px-8" @click="$router.push('/contact')">Consult an AI Architect</v-btn>
      </v-container>
    </section>

    
  </div>
</template>

<script setup>
import { ref } from 'vue'
import dashboardImg from '../../assets/projects/enterprise_hrms.png'


// Import simulator assets
import face1 from '../../assets/testimonials/client_1.png'
import face2 from '../../assets/testimonials/client_2.png'
import face3 from '../../assets/projects/enterprise_hrms.png'

const activeIndex = ref(0)
const isProcessing = ref(false)
const isShutterActive = ref(false)

const mockSubjects = [
  {
    id: 'EMP-4009',
    name: 'Sarah Jenkins',
    vectorScore: '98.9',
    cosVal: '0.884',
    accessLevel: 'level 3 admin',
    accessGranted: true,
    boxX: 130, boxY: 50, boxW: 140, boxH: 140,
    meshDots: [
      { id:1, x: 170, y: 100 }, { id:2, x: 230, y: 100 },
      { id:3, x: 200, y: 130 }, { id:4, x: 180, y: 160 },
      { id:5, x: 220, y: 160 }, { id:6, x: 200, y: 90 }
    ],
    meshPath: 'M 170,100 L 200,90 L 230,100 L 220,160 L 200,130 L 180,160 Z M 200,90 L 200,130 M 170,100 L 200,130 L 230,100',
    img: face1,
  },
  {
    id: 'VIS-9021',
    name: 'Marcus Vance',
    vectorScore: '94.2',
    cosVal: '0.821',
    accessLevel: 'guest lobby',
    accessGranted: true,
    boxX: 120, boxY: 60, boxW: 160, boxH: 150,
    meshDots: [
      { id:1, x: 165, y: 110 }, { id:2, x: 225, y: 110 },
      { id:3, x: 195, y: 140 }, { id:4, x: 175, y: 170 },
      { id:5, x: 215, y: 170 }, { id:6, x: 195, y: 100 }
    ],
    meshPath: 'M 165,110 L 195,100 L 225,110 L 215,170 L 195,140 L 175,170 Z M 195,100 L 195,140 M 165,110 L 195,140 L 225,110',
    img: face2,
  },
  {
    id: 'UNK-0412',
    name: 'Unknown Subject',
    vectorScore: '41.5',
    cosVal: '0.312',
    accessLevel: 'none',
    accessGranted: false,
    boxX: 110, boxY: 40, boxW: 180, boxH: 170,
    meshDots: [
      { id:1, x: 160, y: 100 }, { id:2, x: 240, y: 100 },
      { id:3, x: 200, y: 135 }, { id:4, x: 175, y: 175 },
      { id:5, x: 225, y: 175 }, { id:6, x: 200, y: 80 }
    ],
    meshPath: 'M 160,100 L 200,80 L 240,100 L 225,175 L 200,135 L 175,175 Z M 200,80 L 200,135 M 160,100 L 200,135 L 240,100',
    img: face3,
  }
]

const activeSubject = ref(mockSubjects[0])

const scrollToDemo = () => {
  const el = document.getElementById('demo-section')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const triggerNextSubject = () => {
  isProcessing.value = true
  isShutterActive.value = true
  setTimeout(() => {
    isShutterActive.value = false
  }, 300)
  
  setTimeout(() => {
    activeIndex.value = (activeIndex.value + 1) % mockSubjects.length
    activeSubject.value = mockSubjects[activeIndex.value]
    isProcessing.value = false
  }, 1000)
}

const techSteps = [
  {
    title: 'InsightFace Biometrics',
    desc: 'Extracts 512-dimensional floating vector embeddings using ArcFace networks, optimized for pose invariant accuracy.',
    icon: 'mdi-security',
    glow: 'rgba(124,77,255,0.08)',
    tags: ['InsightFace', 'ArcFace', 'TensorRT']
  },
  {
    title: 'Anti-Spoofing Engine',
    desc: 'Liveness checking protects entry systems against print, video replay, and 3D silicone mask penetration vectors.',
    icon: 'mdi-fingerprint',
    glow: 'rgba(0,229,255,0.08)',
    tags: ['Depth Check', 'LivenessNet', 'IR Sensing']
  },
  {
    title: 'Shared Memory DB Lookup',
    desc: 'Speeds comparison lookups of millions of identity profiles by keeping matching indices pinned to shared GPU-host cache tables.',
    icon: 'mdi-database-eye-outline',
    glow: 'rgba(124,77,255,0.08)',
    tags: ['Milvus DB', 'Redis Cache', 'GPU Cluster']
  }
]
</script>

<style scoped>
.product-page { background: #07091a; min-height: 100vh; }
.hero-title {
  font-size: clamp(2.4rem, 5vw, 3.8rem);
  font-weight: 900;
  line-height: 1.1;
  letter-spacing: -0.02em;
}
.hero-image-wrap {
  position: relative;
  border-radius: 20px;
  overflow: hidden;
  border: 1.5px solid rgba(255, 255, 255, 0.08);
}
.hero-product-img {
  width: 100%;
  height: auto;
  display: block;
}
.glowing-border-overlay {
  position: absolute;
  inset: 0;
  border: 1px solid rgba(124, 77, 255, 0.3);
  box-shadow: inset 0 0 20px rgba(124,77,255,0.1);
  pointer-events: none;
}
.video-simulation-wrap {
  position: relative;
  width: 100%;
  height: 280px;
  border-radius: 12px;
  overflow: hidden;
  background: #000;
}
.surveillance-overlay {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  z-index: 5;
  pointer-events: none;
}
.demo-video-placeholder {
  width: 100%;
  height: 100%;
  object-fit: cover;
  opacity: 0.82;
}
.simulation-shutter-overlay {
  position: absolute;
  inset: 0;
  background: #000;
  z-index: 10;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.1s ease;
}
.simulation-shutter-overlay.triggered {
  opacity: 0.95;
}
.meta-row {
  display: flex;
  justify-content: space-between;
  border-bottom: 1px solid rgba(255,255,255,0.06);
  padding-bottom: 8px;
}
.meta-label {
  color: rgba(255, 255, 255, 0.45);
  font-size: 0.82rem;
}
.meta-value {
  color: white;
  font-size: 0.88rem;
}
.log-terminal {
  background: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 8px;
}
.log-content {
  font-size: 0.72rem;
  line-height: 1.8;
}
.tech-icon-circle {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1.5px solid rgba(0, 229, 255, 0.2);
}
.tech-icon-circle.purple-theme {
  border-color: rgba(124, 77, 255, 0.2);
}
.tech-subtag {
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.08);
  color: rgba(255,255,255,0.65);
  padding: 4px 10px;
  border-radius: 30px;
  font-size: 0.7rem;
}
.gap-4 { gap: 16px; }
.py-24 { padding-top: 96px !important; padding-bottom: 96px !important; }
</style>
