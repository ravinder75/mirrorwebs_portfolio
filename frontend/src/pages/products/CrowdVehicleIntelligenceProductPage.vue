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
          <v-col cols="12" lg="7">
            <div class="section-label">Real-Time Video Analytics</div>
            <h1 class="hero-title text-white mb-4">
              Crowd & Vehicle<br>
              <span class="glow-text">Intelligence System</span>
            </h1>
            <p class="section-subtitle mb-8" style="font-size:1.08rem; max-width: 650px; line-height:1.75;">
              An advanced video analytics solution developed for smart surveillance, public safety, traffic monitoring, and industrial security. Automatically detect, count, track, and analyze people and vehicles from live CCTV or RTSP streams.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="large" class="btn-primary px-8" height="48" @click="scrollToDemo">
                View Live Simulator
              </v-btn>
              <v-btn size="large" class="btn-outline px-8" height="48" @click="$router.push('/contact')">
                Request Demo Deployment
              </v-btn>
            </div>
          </v-col>
          <v-col cols="12" lg="5" class="d-none d-lg-block">
            <div class="hero-image-wrap">
              <img :src="dashboardImg" class="hero-product-img" alt="Crowd & Vehicle Intelligence Dashboard" />
              <div class="glowing-border-overlay"></div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- CORE OVERVIEW STATS -->
    <section class="py-16" style="background: rgba(7, 9, 26, 0.4);">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col cols="12" md="4" v-for="(hl, idx) in highlights" :key="idx">
            <div class="glass-card pa-6 h-100 border-glow-hover">
              <div class="d-flex align-center mb-3">
                <v-icon :icon="hl.icon" color="primary" size="28" class="mr-3"></v-icon>
                <h3 class="text-white font-weight-bold" style="font-size:1.1rem">{{ hl.title }}</h3>
              </div>
              <p class="section-subtitle text-body-2 mb-0" style="line-height:1.6">{{ hl.desc }}</p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- INTERACTIVE SIMULATION -->
    <section id="demo-section" class="py-24" style="background: rgba(255,255,255,0.015);">
      <v-container style="max-width:1100px">
        <div class="text-center mb-12">
          <div class="section-label justify-center">Analytics Engine Sim</div>
          <h2 class="section-title text-white glow-text mb-3" style="font-size:2.2rem">Intelligence Dashboard</h2>
          <p class="section-subtitle max-w-600 mx-auto">Toggle between different traffic scenarios to see the real-time counting model, zone restrictions, and alert threshold triggers.</p>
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
                  
                  <!-- Virtual Zone bounds -->
                  <polygon points="50,140 180,110 320,180 120,230" fill="rgba(0, 229, 255, 0.08)" stroke="#00E5FF" stroke-width="1.5" stroke-dasharray="3 3" />
                  <text x="60" y="155" fill="#00E5FF" font-size="8" font-family="monospace">VIRTUAL ZONE A (RESTRICTED)</text>

                  <!-- Bounding boxes for objects -->
                  <g v-for="obj in activeScenario.objects" :key="obj.id">
                    <rect :x="obj.x" :y="obj.y" :width="obj.w" :height="obj.h" fill="none" :stroke="obj.type === 'alert' ? '#FF5252' : '#7C4DFF'" stroke-width="1.5" />
                    <!-- Label -->
                    <rect :x="obj.x" :y="obj.y - 14" :width="obj.labelW" height="14" :fill="obj.type === 'alert' ? '#FF5252' : '#7C4DFF'" />
                    <text :x="obj.x + 3" :y="obj.y - 4" fill="white" font-size="8" font-weight="bold" font-family="monospace">{{ obj.label }}</text>
                  </g>

                  <!-- Status Bar -->
                  <text x="20" y="30" fill="rgba(255,255,255,0.7)" font-size="10" font-family="monospace">ANALYTICS: LIVE_FEED_04</text>
                  <text x="310" y="30" fill="rgba(0,229,255,0.8)" font-size="9" font-family="monospace">FPS: 29.97</text>
                </svg>
                <img :src="activeScenario.img" class="demo-video-placeholder" />
                <div class="simulation-shutter-overlay" :class="{ triggered: isShutterActive }"></div>
              </div>
              
              <div class="d-flex justify-space-between align-center mt-4 px-2">
                <v-btn class="btn-primary" @click="cycleScenario" :loading="isProcessing">
                  Simulate Next Scenario
                  <v-icon icon="mdi-sync" class="ml-1"></v-icon>
                </v-btn>
                <div class="text-caption text-cyan font-weight-bold">Active: {{ activeScenario.scenarioName }}</div>
              </div>
            </div>
          </v-col>

          <v-col cols="12" md="5">
            <div class="glass-card pa-6 h-100 d-flex flex-column">
              <h3 class="text-white font-weight-bold mb-4" style="font-size: 1.15rem;">Live Analytics Metrics</h3>
              
              <div class="d-flex flex-column gap-3 flex-grow-1">
                <div class="meta-row">
                  <span class="meta-label">Scenario Name:</span>
                  <span class="meta-value text-white font-weight-bold">{{ activeScenario.scenarioName }}</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Total People Count:</span>
                  <span class="meta-value text-cyan font-weight-bold font-family-monospace" style="font-size:1.1rem">
                    {{ activeScenario.peopleCount }}
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Total Vehicle Count:</span>
                  <span class="meta-value text-white font-weight-bold font-family-monospace" style="font-size:1.1rem">
                    {{ activeScenario.vehicleCount }}
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Crowd Density Status:</span>
                  <span class="meta-value">
                    <span :class="activeScenario.densityColor" class="font-weight-bold">
                      {{ activeScenario.density }}
                    </span>
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Alert Trigger Status:</span>
                  <span class="meta-value">
                    <span v-if="activeScenario.alertTriggered" class="text-error font-weight-bold">
                      <v-icon icon="mdi-alert-circle" color="error" size="16" class="mr-1"></v-icon>
                      CRITICAL THRESHOLD EXCEEDED
                    </span>
                    <span v-else class="text-success font-weight-bold">
                      <v-icon icon="mdi-check-circle" color="success" size="16" class="mr-1"></v-icon>
                      SAFE ZONE LIMITS
                    </span>
                  </span>
                </div>

                <div class="log-terminal pa-3 mt-4 flex-grow-1">
                  <div class="log-title font-weight-bold text-caption text-grey mb-2">INTELLIGENCE MODULE SYSTEM LOGS:</div>
                  <div class="log-content text-caption font-family-monospace">
                    <div class="text-grey">[01:14:01] Ingested live RTSP stream segment</div>
                    <div class="text-purple">[01:14:02] Model parsing: vehicle classification indices initialized</div>
                    <div class="text-cyan">[01:14:03] Density Evaluator: {{ activeScenario.densityMsg }}</div>
                    <div v-if="activeScenario.alertTriggered" class="text-error font-weight-bold">
                      [01:14:04] WARNING: {{ activeScenario.alertMsg }}
                    </div>
                    <div v-else class="text-success">[01:14:04] System: All zones status normal</div>
                  </div>
                </div>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- CORE FEATURES SECTION -->
    <section class="py-24" style="background: rgba(7, 9, 26, 0.6);">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <div class="section-label justify-center">Features</div>
          <h2 class="section-title text-white glow-text mb-4" style="font-size:2.3rem">Advanced System Features</h2>
          <p class="section-subtitle max-w-600 mx-auto">Intelligent surveillance automation built on advanced Computer Vision models to reduce manual security effort.</p>
        </div>

        <v-row>
          <v-col cols="12" sm="6" md="4" v-for="(feat, idx) in features" :key="idx">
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

    <!-- TARGET ENVIRONMENTS SECTION -->
    <section class="py-24" style="background: rgba(255, 255, 255, 0.01);">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <div class="section-label justify-center">Deployment Target Sectors</div>
          <h2 class="section-title text-white glow-text mb-4" style="font-size:2.3rem">Where It Fits</h2>
          <p class="section-subtitle max-w-600 mx-auto">Helping industries improve public safety, security, and response efficiency through proactive surveillance.</p>
        </div>

        <v-row>
          <v-col cols="12" sm="6" md="4" v-for="(env, idx) in targets" :key="idx">
            <div class="use-case-card relative overflow-hidden h-100 d-flex flex-column">
              <div class="use-case-img-wrap" style="cursor: pointer;" @click="env.link ? $router.push(env.link) : null">
                <img :src="env.img" :alt="env.title" class="use-case-bg-img" />
                <div class="use-case-overlay"></div>
              </div>
              <div class="use-case-content pa-6 relative z-10 flex-grow-1 d-flex flex-column">
                <h3 class="text-white font-weight-bold mb-2" style="font-size:1.1rem">{{ env.title }}</h3>
                <p class="section-subtitle text-body-2 mb-4 flex-grow-1" style="line-height:1.6; color:rgba(255,255,255,0.7)">{{ env.desc }}</p>
                <div v-if="env.link">
                  <v-btn variant="text" color="#00E5FF" class="px-0 font-weight-bold" style="text-transform:none;" @click="$router.push(env.link)">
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
        <h2 class="text-white font-weight-bold mb-4" style="font-size:1.8rem">Transform Your Security infrastructure</h2>
        <p class="section-subtitle mb-8">Discuss deployment options for smart cameras, control room alert panels, or customized video analytic servers.</p>
        <v-btn size="x-large" class="btn-primary px-8" @click="$router.push('/contact')">Consult an Analytics Expert</v-btn>
      </v-container>
    </section>

    
  </div>
</template>

<script setup>
import { ref } from 'vue'
import dashboardImg from '../../assets/projects/anpr_system.png'


// Import simulation assets
import imgTeam from '../../assets/projects/enterprise_hrms.png'
import imgOffice from '../../assets/projects/e_office.png'
import imgFleet from '../../assets/projects/fleet_erp.png'
import imgFuel from '../../assets/projects/auto_fuel.png'
import imgHighway from '../../assets/projects/anpr_system.png'
import imgConstruction from '../../assets/projects/construction_erp.png'

const isProcessing = ref(false)
const isShutterActive = ref(false)
const activeIndex = ref(0)

const highlights = [
  {
    icon: 'mdi-security',
    title: 'AI Smart Surveillance',
    desc: 'Uses real-time Computer Vision models to automatically track, count, and analyze people and vehicles from live RTSP feeds.'
  },
  {
    icon: 'mdi-google-circles-extended',
    title: 'Crowd Density Analytics',
    desc: 'Instantly gauges occupancy levels, identifies overcrowded zones, and issues alarms when thresholds are exceeded.'
  },
  {
    icon: 'mdi-alarm-light-outline',
    title: 'Zone-Based Monitoring',
    desc: 'Define custom polygons for high-risk or prohibited virtual zones. Automatically flags intruders with snapshots.'
  }
]

const mockScenarios = [
  {
    scenarioName: 'Corporate Office - Access Lobby',
    img: imgOffice,
    peopleCount: 12,
    vehicleCount: 0,
    density: 'MODERATE DENSITY',
    densityColor: 'text-success',
    alertTriggered: false,
    densityMsg: 'Lobby occupancy inside safe parameters (12 Persons)',
    alertMsg: '',
    objects: [
      { id: 1, x: 80, y: 70, w: 40, h: 100, label: 'Person [98.5%]', labelW: 75, type: 'normal' },
      { id: 2, x: 140, y: 80, w: 45, h: 90, label: 'Person [97.9%]', labelW: 75, type: 'normal' },
      { id: 3, x: 260, y: 65, w: 50, h: 110, label: 'Person [99.1%]', labelW: 75, type: 'normal' }
    ]
  },
  {
    scenarioName: 'Public Event & Transit Security',
    img: imgTeam,
    peopleCount: 42,
    vehicleCount: 1,
    density: 'OVERCROWDED WARNING',
    densityColor: 'text-error',
    alertTriggered: true,
    densityMsg: 'Density exceeded warning thresholds in Sector 3',
    alertMsg: 'Overcrowded zone alert dispatched to Control Room!',
    objects: [
      { id: 1, x: 60, y: 80, w: 35, h: 90, label: 'Crowded [94%]', labelW: 70, type: 'alert' },
      { id: 2, x: 110, y: 90, w: 40, h: 80, label: 'Crowded [96%]', labelW: 70, type: 'alert' },
      { id: 3, x: 160, y: 75, w: 45, h: 95, label: 'Crowded [99%]', labelW: 70, type: 'alert' },
      { id: 4, x: 280, y: 120, w: 90, h: 60, label: 'Service Car [98%]', labelW: 85, type: 'normal' }
    ]
  },
  {
    scenarioName: 'Industrial Site & Loading Area',
    img: imgConstruction,
    peopleCount: 3,
    vehicleCount: 6,
    density: 'LOW OCCUPANCY',
    densityColor: 'text-success',
    alertTriggered: false,
    densityMsg: 'Logistics dock area: 3 Persons and 6 heavy vehicles',
    alertMsg: '',
    objects: [
      { id: 1, x: 50, y: 100, w: 120, h: 80, label: 'Heavy Truck [98%]', labelW: 90, type: 'normal' },
      { id: 2, x: 220, y: 110, w: 90, h: 70, label: 'Dumper Truck [97%]', labelW: 90, type: 'normal' },
      { id: 3, x: 180, y: 130, w: 25, h: 60, label: 'Worker [99%]', labelW: 65, type: 'normal' }
    ]
  }
]

const activeScenario = ref(mockScenarios[0])

const scrollToDemo = () => {
  const el = document.getElementById('demo-section')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const cycleScenario = () => {
  isProcessing.value = true
  isShutterActive.value = true
  setTimeout(() => {
    isShutterActive.value = false
  }, 250)
  
  setTimeout(() => {
    activeIndex.value = (activeIndex.value + 1) % mockScenarios.length
    activeScenario.value = mockScenarios[activeIndex.value]
    isProcessing.value = false
  }, 850)
}

const features = [
  {
    icon: 'mdi-human-queue',
    title: 'Real-Time People & Vehicle Counting',
    desc: 'Accurately counts people and vehicles entering or exiting designated surveillance zones with low-latency trackers.'
  },
  {
    icon: 'mdi-alert-box-outline',
    title: 'Smart Threshold Alerts',
    desc: 'Instantly alerts control rooms and dispatches notifications when density registers above safe parameters.'
  },
  {
    icon: 'mdi-vector-polygon',
    title: 'Intelligent Zone Monitoring',
    desc: 'Create virtual barrier outlines. Auto-flags intrusions, tailgating, or crowd gathering in restricted high-risk locations.'
  },
  {
    icon: 'mdi-view-dashboard-outline',
    title: 'Advanced Dashboards',
    desc: 'Access heatmaps, live status indicators, historical traffic curves, and custom PDF reporting options.'
  },
  {
    icon: 'mdi-video-outline',
    title: 'Multiple RTSP Stream Ingestion',
    desc: 'Easily hooks into existing camera installations without requiring new expensive biometric sensors.'
  },
  {
    icon: 'mdi-email-alert-outline',
    title: 'Instant Action Trigger',
    desc: 'Triggers alerts with exact camera ID details, timestamp logs, and event image snapshots for fast audit verification.'
  }
]

const targets = [
  {
    title: 'Smart Cities & Traffic Control',
    desc: 'Improves urban planning, monitors public walkways, detects peak transit bottlenecks, and checks traffic density.',
    img: imgHighway,
    link: '/products/anpr'
  },
  {
    title: 'Railway Stations & Airports',
    desc: 'Maintains transit flow safety, flags crowded platforms, and secures boarding entry perimeters.',
    img: imgFleet,
    link: '/products/fleet-management-erp'
  },
  {
    title: 'Shopping Malls & Stadiums',
    desc: 'Provides footfall analytics, counts vehicle entrance trends, and controls crowd surges at exit tunnels.',
    img: imgOffice
  },
  {
    title: 'Fuel Stations & Parking Lots',
    desc: 'Identifies unauthorized vehicle positioning, counts occupancy rates, and tracks queue waiting periods.',
    img: imgFuel,
    link: '/products/auto-fuel-dispensing'
  },
  {
    title: 'Factories & Industrial Sites',
    desc: 'Secures material docks, checks worker safety gear zones, and warns when personnel cross loading boundaries.',
    img: imgConstruction,
    link: '/products/construction-erp'
  },
  {
    title: 'Government Facilities & Events',
    desc: 'Automates security perimeters for high-profile summits, state buildings, and large spectator congregations.',
    img: imgTeam,
    link: '/products/enterprise-hrms'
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

.text-success { color: #00E5FF !important; }
.text-error { color: #FF5252 !important; }

.gap-4 { gap: 16px; }
.py-24 { padding-top: 96px !important; padding-bottom: 96px !important; }
</style>
