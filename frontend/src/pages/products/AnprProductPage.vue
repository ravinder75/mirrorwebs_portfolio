<template>
  <div class="product-page">
    <!-- HERO SECTION -->
    <section class="page-hero">
      <div class="page-hero-bg" :style="{ backgroundImage: `url(${dashboardImg})`, backgroundSize: 'cover', backgroundPosition: 'center', opacity: '0.12' }"></div>
      <div class="page-hero-grid"></div>
      <div class="orb orb-blue" style="width:500px;height:500px;top:-100px;right:-100px;opacity:0.18"></div>
      <div class="orb orb-purple" style="width:600px;height:600px;bottom:-200px;left:-150px;opacity:0.15"></div>

      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16">
        <v-row align="center">
          <v-col cols="12" lg="6">
            <div class="section-label">AI-Powered Smart Surveillance</div>
            <h1 class="hero-title text-white mb-4">
              Automatic Number<br>
              <span class="glow-text">Plate Recognition</span>
            </h1>
            <p class="section-subtitle mb-8" style="font-size:1.1rem; max-width: 580px; line-height:1.7;">
              An enterprise-grade smart surveillance solution designed to automatically detect, track, and recognize vehicle number plates from live CCTV or RTSP camera streams in real time.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="large" class="btn-primary px-8" height="48" @click="scrollToDemo">
                Launch Live Simulator
              </v-btn>
              <v-btn size="large" class="btn-outline px-8" height="48" @click="$router.push('/contact')">
                Request Integration
              </v-btn>
            </div>
          </v-col>
          <v-col cols="12" lg="6" class="d-none d-lg-block">
            <div class="hero-image-wrap">
              <img :src="dashboardImg" class="hero-product-img" alt="ANPR Dashboard" />
              <div class="glowing-border-overlay"></div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- HIGHLIGHT CARDS -->
    <section class="py-16" style="background: rgba(7, 9, 26, 0.4);">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col cols="12" md="4" v-for="(hl, idx) in highlights" :key="idx">
            <div class="glass-card pa-6 h-100 border-glow-hover">
              <v-icon :icon="hl.icon" color="primary" size="32" class="mb-4"></v-icon>
              <h3 class="text-white font-weight-bold mb-2" style="font-size:1.1rem">{{ hl.title }}</h3>
              <p class="section-subtitle text-body-2 mb-0" style="line-height:1.6">{{ hl.desc }}</p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- LIVE DEMO INTERACTIVE SECTION -->
    <section id="demo-section" class="py-24" style="background: rgba(255,255,255,0.015);">
      <v-container style="max-width:1100px">
        <div class="text-center mb-12">
          <div class="section-label justify-center">Real-Time Simulation</div>
          <h2 class="section-title text-white glow-text mb-3" style="font-size:2.2rem">ANPR Simulator Feed</h2>
          <p class="section-subtitle max-w-600 mx-auto">Click "Process Next Vehicle" to simulate our edge-AI model parsing camera streams, recognizing vehicle category, and matching plates.</p>
        </div>

        <v-row justify="center">
          <v-col cols="12" md="7">
            <div class="glass-card demo-feed-card pa-4 relative overflow-hidden">
              <div class="video-simulation-wrap">
                <!-- SVG-based surveillance overlay -->
                <svg class="surveillance-overlay" viewBox="0 0 400 240">
                  <!-- Corner bounds -->
                  <path d="M 10,30 L 10,10 L 30,10" fill="none" stroke="#00E5FF" stroke-width="2" />
                  <path d="M 390,30 L 390,10 L 370,10" fill="none" stroke="#00E5FF" stroke-width="2" />
                  <path d="M 10,210 L 10,230 L 30,230" fill="none" stroke="#00E5FF" stroke-width="2" />
                  <path d="M 390,210 L 390,230 L 370,230" fill="none" stroke="#00E5FF" stroke-width="2" />
                  
                  <!-- Detection box -->
                  <rect v-if="activeVehicle" :x="activeVehicle.boxX" :y="activeVehicle.boxY" :width="activeVehicle.boxW" :height="activeVehicle.boxH" fill="none" stroke="#7C4DFF" stroke-dasharray="4 2" stroke-width="2" />
                  
                  <!-- License Plate Tag overlay -->
                  <g v-if="activeVehicle">
                    <rect :x="activeVehicle.plateX" :y="activeVehicle.plateY - 18" :width="75" height="18" fill="#00E5FF" />
                    <text :x="activeVehicle.plateX + 4" :y="activeVehicle.plateY - 5" fill="#07091A" font-size="10" font-weight="900" font-family="monospace">
                      {{ activeVehicle.plateText }}
                    </text>
                    <rect :x="activeVehicle.plateX" :y="activeVehicle.plateY" :width="activeVehicle.plateW" :height="activeVehicle.plateH" fill="none" stroke="#00E5FF" stroke-width="2" />
                  </g>

                  <!-- Status Bar -->
                  <text x="20" y="30" fill="rgba(255,255,255,0.7)" font-size="10" font-family="monospace">REC [●] LIVE SURVEILLANCE</text>
                  <text x="20" y="45" fill="rgba(255,255,255,0.7)" font-size="9" font-family="monospace">RTSP CAMERA STREAM: ONLINE</text>
                  <text x="320" y="30" fill="rgba(0,229,255,0.8)" font-size="9" font-family="monospace">FPS: 30.00</text>
                </svg>
                <img :src="activeVehicle ? activeVehicle.img : ''" class="demo-video-placeholder" />
                <div class="simulation-shutter-overlay" :class="{ triggered: isShutterActive }"></div>
              </div>
              
              <div class="d-flex justify-space-between align-center mt-4 px-2">
                <v-btn class="btn-primary" @click="triggerNextVehicle" :loading="isProcessing">
                  Process Next Vehicle
                  <v-icon icon="mdi-chevron-right" class="ml-1"></v-icon>
                </v-btn>
                <div class="text-caption text-grey">Click to simulate next frame capture.</div>
              </div>
            </div>
          </v-col>

          <v-col cols="12" md="5">
            <div class="glass-card pa-6 h-100 d-flex flex-column">
              <h3 class="text-white font-weight-bold mb-4" style="font-size: 1.15rem;">Detection Metadata</h3>
              
              <div v-if="activeVehicle" class="d-flex flex-column gap-3 flex-grow-1">
                <div class="meta-row">
                  <span class="meta-label">Vehicle Type:</span>
                  <span class="meta-value text-white font-weight-bold text-uppercase">{{ activeVehicle.category }}</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Detected Plate Number:</span>
                  <span class="meta-value text-cyan font-weight-black font-family-monospace" style="font-size:1.1rem">{{ activeVehicle.plateText }}</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Extraction Accuracy:</span>
                  <span class="meta-value">{{ activeVehicle.confidence }}% (YOLO + OCR)</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Central DB State:</span>
                  <span class="meta-value text-success font-weight-bold">
                    <v-icon icon="mdi-database-check" size="14" class="mr-1"></v-icon>
                    RECORDED & LOGGED
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Alert Status:</span>
                  <span class="meta-value">
                    <span v-if="activeVehicle.flagged" class="text-error font-weight-bold">
                      <v-icon icon="mdi-alert-decagram" color="error" size="16" class="mr-1"></v-icon>
                      BLACKLISTED ALERT
                    </span>
                    <span v-else class="text-success font-weight-bold">
                      <v-icon icon="mdi-checkbox-marked-circle" color="success" size="16" class="mr-1"></v-icon>
                      WHITELISTED PASS
                    </span>
                  </span>
                </div>

                <div class="log-terminal pa-3 mt-4 flex-grow-1">
                  <div class="log-title font-weight-bold text-caption text-grey mb-2">SURVEILLANCE PROCESS LOGGER:</div>
                  <div class="log-content text-caption font-family-monospace">
                    <div class="text-grey">[{{ activeVehicle.timestamp }}] RTSP stream frames decoded</div>
                    <div class="text-purple">[{{ activeVehicle.timestamp }}] YOLO Model: detected {{ activeVehicle.category }}</div>
                    <div class="text-cyan">[{{ activeVehicle.timestamp }}] OCR Engine: extracted plate "{{ activeVehicle.plateText }}"</div>
                    <div class="text-success">[{{ activeVehicle.timestamp }}] Sync: committed to SQL Central Database</div>
                  </div>
                </div>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- FEATURE GRID SECTION -->
    <section class="py-24" style="background: rgba(7, 9, 26, 0.6);">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <div class="section-label justify-center">Product Capabilities</div>
          <h2 class="section-title text-white glow-text mb-4" style="font-size:2.3rem">Advanced ANPR Features</h2>
          <p class="section-subtitle max-w-600 mx-auto">Equipped with custom Deep Learning frameworks to achieve robust recognition metrics across conditions.</p>
        </div>

        <v-row>
          <v-col cols="12" sm="6" md="4" v-for="feat in features" :key="feat.title">
            <div class="glass-card pa-6 h-100 d-flex flex-column justify-space-between">
              <div>
                <div class="feature-icon-wrap mb-4">
                  <v-icon :icon="feat.icon" color="primary" size="24"></v-icon>
                </div>
                <h3 class="text-white font-weight-bold mb-2" style="font-size:1.05rem">{{ feat.title }}</h3>
                <p class="section-subtitle text-body-2 mb-0" style="line-height:1.6">{{ feat.desc }}</p>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- USE CASES SECTOR GRID -->
    <section class="py-24" style="background: rgba(255, 255, 255, 0.01);">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <div class="section-label justify-center">Operational Environments</div>
          <h2 class="section-title text-white glow-text mb-4" style="font-size:2.3rem">Target Environments</h2>
          <p class="section-subtitle max-w-600 mx-auto">Helping enterprises and smart city initiatives improve automation, high security, and operational efficiency.</p>
        </div>

        <v-row>
          <v-col cols="12" sm="6" md="4" v-for="useCase in useCases" :key="useCase.title">
            <div class="use-case-card relative overflow-hidden h-100 d-flex flex-column">
              <div class="use-case-img-wrap" style="cursor: pointer;" @click="useCase.link ? $router.push(useCase.link) : null">
                <img :src="useCase.img" :alt="useCase.title" class="use-case-bg-img" />
                <div class="use-case-overlay"></div>
              </div>
              <div class="use-case-content pa-6 relative z-10 flex-grow-1 d-flex flex-column">
                <h3 class="text-white font-weight-bold mb-2" style="font-size:1.1rem">{{ useCase.title }}</h3>
                <p class="section-subtitle text-body-2 mb-4 flex-grow-1" style="line-height:1.6; color:rgba(255,255,255,0.7)">{{ useCase.desc }}</p>
                <div v-if="useCase.link">
                  <v-btn variant="text" color="#00E5FF" class="px-0 font-weight-bold" style="text-transform:none;" @click="$router.push(useCase.link)">
                    View Details <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon>
                  </v-btn>
                </div>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <section class="py-16 text-center" style="border-top:1px solid rgba(255,255,255,0.06); background: rgba(7, 9, 26, 0.8);">
      <v-container style="max-width:800px">
        <h2 class="text-white font-weight-bold mb-4" style="font-size:1.8rem">Ready to deploy ANPR at your facility?</h2>
        <p class="section-subtitle mb-8">Discuss deployment options for on-premises edge appliances, NVIDIA Jetson platforms, or cloud processing.</p>
        <v-btn size="x-large" class="btn-primary px-8" @click="$router.push('/contact')">Talk to an AI Architect</v-btn>
      </v-container>
    </section>

    
  </div>
</template>

<script setup>
import { ref } from 'vue'
import dashboardImg from '../../assets/projects/anpr_system.png'


// Import simulator assets
import imgHighway from '../../assets/projects/anpr_system.png'
import imgFleet from '../../assets/projects/fleet_erp.png'
import imgFuel from '../../assets/projects/auto_fuel.png'
import imgOffice from '../../assets/projects/e_office.png'
import imgTeam from '../../assets/projects/enterprise_hrms.png'
import imgConstruction from '../../assets/projects/construction_erp.png'

const activeIndex = ref(0)
const isProcessing = ref(false)
const isShutterActive = ref(false)

const highlights = [
  {
    icon: 'mdi-video-outline',
    title: 'Multi-Camera Monitoring',
    desc: 'Capable of ingest-processing multiple high-resolution CCTV or RTSP stream pipelines simultaneously with low-latency edge scaling.'
  },
  {
    icon: 'mdi-car-multiple',
    title: 'Vehicle Type Detection',
    desc: 'Deep learning categorization filters and tracks different types of vehicles including cars, bikes, trucks, and buses.'
  },
  {
    icon: 'mdi-database-cog-outline',
    title: 'Central Database Storage',
    desc: 'Instantly indexes and stores recognized plates, timestamps, and confidence ratings in a structured database for audit trails.'
  }
]

const mockVehicles = [
  {
    plateText: 'TS09PA2070',
    confidence: '99.4',
    category: 'police patrol (car)',
    timestamp: '01:10:41',
    flagged: false,
    boxX: 80, boxY: 100, boxW: 240, boxH: 100,
    plateX: 160, plateY: 165, plateW: 80, plateH: 24,
    img: imgHighway,
    trackId: '109',
  },
  {
    plateText: 'KA51MD9004',
    confidence: '98.7',
    category: 'delivery truck',
    timestamp: '01:11:02',
    flagged: true,
    boxX: 100, boxY: 80, boxW: 200, boxH: 120,
    plateX: 170, plateY: 150, plateW: 75, plateH: 22,
    img: imgFleet,
    trackId: '112',
  },
  {
    plateText: 'MH02BY3003',
    confidence: '97.9',
    category: 'private bus',
    timestamp: '01:11:15',
    flagged: false,
    boxX: 90, boxY: 90, boxW: 220, boxH: 110,
    plateX: 165, plateY: 155, plateW: 80, plateH: 23,
    img: imgFuel,
    trackId: '115',
  }
]

const activeVehicle = ref(mockVehicles[0])

const scrollToDemo = () => {
  const el = document.getElementById('demo-section')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const triggerNextVehicle = () => {
  isProcessing.value = true
  isShutterActive.value = true
  setTimeout(() => {
    isShutterActive.value = false
  }, 250)
  
  setTimeout(() => {
    activeIndex.value = (activeIndex.value + 1) % mockVehicles.length
    activeVehicle.value = mockVehicles[activeIndex.value]
    isProcessing.value = false
  }, 850)
}

const features = [
  {
    icon: 'mdi-layers-outline',
    title: 'YOLO Detection Model',
    desc: 'Employs tailored YOLO neural network topologies to pinpoint vehicle boundaries and plate frames with 99.2% speed reliability.'
  },
  {
    icon: 'mdi-text-recognition',
    title: 'High-Precision OCR',
    desc: 'Uses state-of-the-art Optical Character Recognition pipelines to accurately extract characters even under bad glare or low angles.'
  },
  {
    icon: 'mdi-map-marker-distance',
    title: 'Continuous Tracking',
    desc: 'Keeps track of vehicles across multiple frames, guaranteeing timestamped entrance-to-exit metrics and avoiding double scans.'
  },
  {
    icon: 'mdi-alert-octagon-outline',
    title: 'Blacklist & Whitelist Alerts',
    desc: 'Configure automated push alerts and gate controls when suspicious, stolen, or unregistered vehicles cross detection zones.'
  },
  {
    icon: 'mdi-monitor-dashboard',
    title: 'Dashboard Monitoring',
    desc: 'Features a premium dashboard web layout that maps live traffic flow metrics, counts, alerts, and system health status.'
  },
  {
    icon: 'mdi-history',
    title: 'Audit Logs & Reporting',
    desc: 'Enables administrators to filter history logs by plate text, timeframe, gate, state/district code, or alert status.'
  }
]

const useCases = [
  {
    title: 'Toll Gates & Plaza Automation',
    desc: 'Automates payment lanes by logging vehicle plates in high-speed traffic zones without requiring manual stop controls.',
    img: imgHighway,
    link: '/products/anpr'
  },
  {
    title: 'Smart City & Traffic Control',
    desc: 'Enables traffic flow analytics, offence monitoring, and vehicle counting to build intelligent transit grids.',
    img: imgFleet,
    link: '/products/fleet-management-erp'
  },
  {
    title: 'Parking & Gated Facility Management',
    desc: 'Enhances security for corporate offices, commercial malls, and residential gates with whitelisted automatic barrier release.',
    img: imgOffice
  },
  {
    title: 'Fuel Station Analytics',
    desc: 'Ensures security and logs delivery tanker and private vehicle transactions under various daytime/nighttime lighting setups.',
    img: imgFuel,
    link: '/products/auto-fuel-dispensing'
  },
  {
    title: 'High-Security Surveillance',
    desc: 'Restricts access to critical sites, immediately triggering alerts when a blacklisted vehicle enters security perimeters.',
    img: imgTeam,
    link: '/products/enterprise-hrms'
  },
  {
    title: 'Industrial & Construction Logistics',
    desc: 'Monitors movement of heavy logistics vehicles, dumpers, and supply trucks to prevent resource leakage.',
    img: imgConstruction,
    link: '/products/construction-erp'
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
  border: 1px solid rgba(0, 229, 255, 0.3);
  box-shadow: inset 0 0 20px rgba(0,229,255,0.1);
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
.feature-icon-wrap {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: rgba(0, 229, 255, 0.08);
  border: 1px solid rgba(0, 229, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
}
.border-glow-hover:hover {
  border-color: rgba(0, 229, 255, 0.3) !important;
  box-shadow: 0 10px 30px rgba(0,229,255,0.05) !important;
}

/* Use cases styling */
.use-case-card {
  border-radius: 16px;
  border: 1px solid rgba(255,255,255,0.08);
  background: rgba(10, 13, 35, 0.9);
  transition: all 0.3s ease;
}
.use-case-img-wrap {
  position: relative;
  width: 100%;
  height: 160px;
  overflow: hidden;
}
.use-case-bg-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}
.use-case-card:hover .use-case-bg-img {
  transform: scale(1.1);
}
.use-case-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(7, 9, 26, 1) 0%, rgba(7, 9, 26, 0.2) 100%);
}
.use-case-card:hover {
  transform: translateY(-4px);
  border-color: rgba(0, 229, 255, 0.2);
  box-shadow: 0 15px 40px rgba(0,0,0,0.4);
}

.gap-4 { gap: 16px; }
.py-24 { padding-top: 96px !important; padding-bottom: 96px !important; }
</style>
