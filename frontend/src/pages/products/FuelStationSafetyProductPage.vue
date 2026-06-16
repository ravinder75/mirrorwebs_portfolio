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
            <div class="section-label">Surveillance & Hazard Automation</div>
            <h1 class="hero-title text-white mb-4">
              Fuel Station Safety<br>
              <span class="glow-text">Monitoring System</span>
            </h1>
            <p class="section-subtitle mb-8" style="font-size:1.08rem; max-width: 650px; line-height:1.75;">
              An intelligent safety monitoring platform developed for petrol bunks and fuel stations. Using edge AI computer vision to monitor nozzle movement, vehicle positioning, and hazard triggers in real time.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="large" class="btn-primary px-8" height="48" @click="scrollToDemo">
                View Safety Simulator
              </v-btn>
              <v-btn size="large" class="btn-outline px-8" height="48" @click="$router.push('/contact')">
                Request Deployment
              </v-btn>
            </div>
          </v-col>
          <v-col cols="12" lg="5" class="d-none d-lg-block">
            <div class="hero-image-wrap">
              <img :src="dashboardImg" class="hero-product-img" alt="Fuel Station Safety Dashboard" />
              <div class="glowing-border-overlay"></div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- KEY OVERVIEW -->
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
          <div class="section-label justify-center">Edge Surveillance Engine</div>
          <h2 class="section-title text-white glow-text mb-3" style="font-size:2.2rem">Safety Feed Simulator</h2>
          <p class="section-subtitle max-w-600 mx-auto">Click "Process Next Event" to simulate real-time AI checking nozzle connection, hazard compliance, and phone usage.</p>
        </div>

        <v-row justify="center">
          <v-col cols="12" md="7">
            <div class="glass-card demo-feed-card pa-4 relative overflow-hidden">
              <div class="video-simulation-wrap">
                <!-- SVG-based overlay -->
                <svg class="surveillance-overlay" viewBox="0 0 400 240">
                  <path d="M 10,30 L 10,10 L 30,10" fill="none" stroke="#00E5FF" stroke-width="2" />
                  <path d="M 390,30 L 390,10 L 370,10" fill="none" stroke="#00E5FF" stroke-width="2" />
                  <path d="M 10,210 L 10,230 L 30,230" fill="none" stroke="#00E5FF" stroke-width="2" />
                  <path d="M 390,210 L 390,230 L 370,230" fill="none" stroke="#00E5FF" stroke-width="2" />
                  
                  <!-- Bounding boxes for objects -->
                  <g v-for="obj in activeEvent.objects" :key="obj.id">
                    <rect :x="obj.x" :y="obj.y" :width="obj.w" :height="obj.h" fill="none" :stroke="obj.type === 'alert' ? '#FF5252' : '#00E5FF'" stroke-width="1.8" />
                    <!-- Label -->
                    <rect :x="obj.x" :y="obj.y - 14" :width="obj.labelW" height="14" :fill="obj.type === 'alert' ? '#FF5252' : '#00E5FF'" />
                    <text :x="obj.x + 3" :y="obj.y - 4" fill="white" font-size="8" font-weight="bold" font-family="monospace">{{ obj.label }}</text>
                  </g>

                  <!-- Status Bar -->
                  <text x="20" y="30" fill="rgba(255,255,255,0.7)" font-size="10" font-family="monospace">CAMERA: DISPENSER_BAY_03</text>
                  <text x="320" y="30" fill="rgba(0,229,255,0.8)" font-size="9" font-family="monospace">FPS: 30.00</text>
                </svg>
                <img :src="activeEvent.img" class="demo-video-placeholder" />
                <div class="simulation-shutter-overlay" :class="{ triggered: isShutterActive }"></div>
              </div>
              
              <div class="d-flex justify-space-between align-center mt-4 px-2">
                <v-btn class="btn-primary" @click="cycleEvent" :loading="isProcessing">
                  Process Next Event
                  <v-icon icon="mdi-sync" class="ml-1"></v-icon>
                </v-btn>
                <div class="text-caption text-cyan font-weight-bold">Event: {{ activeEvent.eventName }}</div>
              </div>
            </div>
          </v-col>

          <v-col cols="12" md="5">
            <div class="glass-card pa-6 h-100 d-flex flex-column">
              <h3 class="text-white font-weight-bold mb-4" style="font-size: 1.15rem;">Safety Analytics</h3>
              
              <div class="d-flex flex-column gap-3 flex-grow-1">
                <div class="meta-row">
                  <span class="meta-label">Dispensing Bay:</span>
                  <span class="meta-value text-white font-weight-bold">BAY 3 (ACTIVE)</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Nozzle Insertion status:</span>
                  <span class="meta-value text-cyan font-weight-bold">
                    {{ activeEvent.nozzleStatus }}
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Mobile Phone Detection:</span>
                  <span class="meta-value" :class="activeEvent.phoneClass">
                    {{ activeEvent.phoneStatus }}
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Queue Length (Bay 3):</span>
                  <span class="meta-value text-white">{{ activeEvent.queueCount }} Vehicles</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Safety Status:</span>
                  <span class="meta-value">
                    <span v-if="activeEvent.alertTriggered" class="text-error font-weight-bold">
                      <v-icon icon="mdi-alert" color="error" size="16" class="mr-1"></v-icon>
                      CRITICAL DANGER DETECTED
                    </span>
                    <span v-else class="text-success font-weight-bold">
                      <v-icon icon="mdi-shield-check" color="success" size="16" class="mr-1"></v-icon>
                      SECURE & COMPLIANT
                    </span>
                  </span>
                </div>

                <div class="log-terminal pa-3 mt-4 flex-grow-1">
                  <div class="log-title font-weight-bold text-caption text-grey mb-2">STATION SURVEILLANCE RUN LOGS:</div>
                  <div class="log-content text-caption font-family-monospace">
                    <div class="text-grey">[01:19:01] CCTV feed parsed: FPS 30.0</div>
                    <div class="text-purple">[01:19:02] Model active: vehicle positioning verified</div>
                    <div class="text-cyan">[01:19:03] Nozzle tracker state: {{ activeEvent.nozzleMsg }}</div>
                    <div v-if="activeEvent.alertTriggered" class="text-error font-weight-bold">
                      [01:19:04] ALARM: {{ activeEvent.alertMsg }}
                    </div>
                    <div v-else class="text-success">[01:19:04] Compliance check: 100% OK</div>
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
          <div class="section-label justify-center">Advanced Capabilities</div>
          <h2 class="section-title text-white glow-text mb-4" style="font-size:2.3rem">Intelligent Safety Features</h2>
          <p class="section-subtitle max-w-600 mx-auto">Combining object detection and safety template heuristics to monitor fuel stations without requiring extra hardware.</p>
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

    <!-- CALL TO ACTION -->
    <section class="py-16 text-center" style="border-top:1px solid rgba(255,255,255,0.06); background: rgba(7, 9, 26, 0.8);">
      <v-container style="max-width:800px">
        <h2 class="text-white font-weight-bold mb-4" style="font-size:1.8rem">Secure Your Retail Fuel Infrastructure</h2>
        <p class="section-subtitle mb-8">Discuss deployment options for on-premises edge computing hubs or cloud alert dashboards.</p>
        <v-btn size="x-large" class="btn-primary px-8" @click="$router.push('/contact')">Consult a Safety AI Architect</v-btn>
      </v-container>
    </section>

    
  </div>
</template>

<script setup>
import { ref } from 'vue'
import dashboardImg from '../../assets/projects/auto_fuel.png'


// Import simulation assets
import imgFuel from '../../assets/projects/auto_fuel.png'
import imgFleet from '../../assets/projects/fleet_erp.png'
import imgConstruction from '../../assets/projects/construction_erp.png'

const isProcessing = ref(false)
const isShutterActive = ref(false)
const activeIndex = ref(0)

const highlights = [
  {
    icon: 'mdi-gas-station-outline',
    title: 'Fuel Nozzle Tracking',
    desc: 'Uses AI tracking models to monitor nozzle handling, fuel pipe angle, and insertion status in real time.'
  },
  {
    icon: 'mdi-fire-alert',
    title: 'Spill & Hazard Detection',
    desc: 'Detects fluid leakages or spills around refuelling vehicle tires, issuing warnings to shut down operations.'
  },
  {
    icon: 'mdi-phone-cancel',
    title: 'Prohibited Actions Check',
    desc: 'Flags phone usage or smoking triggers inside refueling areas to prevent potential combustion hazards.'
  }
]

const mockEvents = [
  {
    eventName: 'Safe Dispatch - Vehicle Refuelling',
    img: imgFuel,
    nozzleStatus: 'INSERTED (DISPENSING)',
    phoneStatus: 'NONE DETECTED',
    phoneClass: 'text-success',
    queueCount: 2,
    alertTriggered: false,
    nozzleMsg: 'Nozzle successfully inserted in car fuel tank inlet',
    alertMsg: '',
    objects: [
      { id: 1, x: 100, y: 80, w: 200, h: 100, label: 'Vehicle [99.2%]', labelW: 80, type: 'normal' },
      { id: 2, x: 220, y: 110, w: 40, h: 30, label: 'Nozzle [98.1%]', labelW: 80, type: 'normal' }
    ]
  },
  {
    eventName: 'Unauthorized Mobile Usage Alert',
    img: imgFuel,
    nozzleStatus: 'INSERTED (DISPENSING)',
    phoneStatus: 'MOBILE DETECTED',
    phoneClass: 'text-error font-weight-bold',
    queueCount: 3,
    alertTriggered: true,
    nozzleMsg: 'Nozzle active. Warning: mobile phone detected in bay!',
    alertMsg: 'Mobile phone usage flagged at Dispenser Bay 3!',
    objects: [
      { id: 1, x: 120, y: 90, w: 50, h: 90, label: 'Person [97%]', labelW: 70, type: 'normal' },
      { id: 2, x: 135, y: 100, w: 15, h: 15, label: 'Phone [94%]', labelW: 70, type: 'alert' }
    ]
  },
  {
    eventName: 'Logistics Fleet Ingress Queue',
    img: imgFleet,
    nozzleStatus: 'STANDBY (NO DISPENSING)',
    phoneStatus: 'NONE DETECTED',
    phoneClass: 'text-success',
    queueCount: 5,
    alertTriggered: false,
    nozzleMsg: 'Dispenser standby. Nozzle docked in holster.',
    alertMsg: '',
    objects: [
      { id: 1, x: 60, y: 80, w: 160, h: 110, label: 'Delivery Truck [99%]', labelW: 100, type: 'normal' },
      { id: 2, x: 240, y: 90, w: 140, h: 100, label: 'Logistics SUV [98%]', labelW: 90, type: 'normal' }
    ]
  }
]

const activeEvent = ref(mockEvents[0])

const scrollToDemo = () => {
  const el = document.getElementById('demo-section')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const cycleEvent = () => {
  isProcessing.value = true
  isShutterActive.value = true
  setTimeout(() => {
    isShutterActive.value = false
  }, 250)
  
  setTimeout(() => {
    activeIndex.value = (activeIndex.value + 1) % mockEvents.length
    activeEvent.value = mockEvents[activeIndex.value]
    isProcessing.value = false
  }, 850)
}

const features = [
  {
    icon: 'mdi-hand-pointing-right',
    title: 'Nozzle Movement Analysis',
    desc: 'Monitors fuel nozzle lifting, pipe bending, and vehicle inlet insertion to identify mechanical friction.'
  },
  {
    icon: 'mdi-water-alert-outline',
    title: 'Spill & Leakage Alarms',
    desc: 'Analyzes visual textures of ground space under tires to detect wet petrol/diesel spills instantly.'
  },
  {
    icon: 'mdi-phone-cancel',
    title: 'Cell Phone & Smoking Bans',
    desc: 'Custom-trained models recognize phone shapes held next to ears/cheeks and smoke plumes.'
  },
  {
    icon: 'mdi-car-lane',
    title: 'Vehicle Bay Occupancy',
    desc: 'Logs how long cars remain parked inside bays and measures station traffic flow performance.'
  },
  {
    icon: 'mdi-account-hard-hat-outline',
    title: 'Worker Safety Compliance',
    desc: 'Verifies whether operators wear high-visibility safety jackets and helmets, checking shift compliance.'
  },
  {
    icon: 'mdi-alarm-light-outline',
    title: 'Control Center Alerting',
    desc: 'Integrates directly into station alarm panels and sends real-time alert logs with video snippets.'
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

.text-success { color: #00E5FF !important; }
.text-error { color: #FF5252 !important; }

.gap-4 { gap: 16px; }
.py-24 { padding-top: 96px !important; padding-bottom: 96px !important; }
</style>
