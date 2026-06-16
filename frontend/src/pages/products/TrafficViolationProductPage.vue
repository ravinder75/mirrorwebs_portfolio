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
            <div class="section-label">AI Traffic Enforcement</div>
            <h1 class="hero-title text-white mb-4">
              AI Smart Traffic<br>
              <span class="glow-text">Violation Detection</span>
            </h1>
            <p class="section-subtitle mb-8" style="font-size:1.08rem; max-width: 650px; line-height:1.75;">
              An advanced traffic surveillance platform capable of detecting traffic rule violations such as wrong-side driving, red-light jumping, helmet violations, and over-speeding using real-time AI analytics.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="large" class="btn-primary px-8" height="48" @click="scrollToDemo">
                View Violation Simulator
              </v-btn>
              <v-btn size="large" class="btn-outline px-8" height="48" @click="$router.push('/contact')">
                Request Deployment
              </v-btn>
            </div>
          </v-col>
          <v-col cols="12" lg="5" class="d-none d-lg-block">
            <div class="hero-image-wrap">
              <img :src="dashboardImg" class="hero-product-img" alt="Traffic Violation Dashboard" />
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
          <div class="section-label justify-center">Deep Learning Enforcement</div>
          <h2 class="section-title text-white glow-text mb-3" style="font-size:2.2rem">Enforcement Feed Simulator</h2>
          <p class="section-subtitle max-w-600 mx-auto">Click "Process Next Violation" to simulate the system tracking vehicles, classifying violations, and running ANPR extraction.</p>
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
                  <text x="20" y="30" fill="rgba(255,255,255,0.7)" font-size="10" font-family="monospace">CAMERA: JUNCTION_WEST_02</text>
                  <text x="320" y="30" fill="rgba(0,229,255,0.8)" font-size="9" font-family="monospace">FPS: 29.97</text>
                </svg>
                <img :src="activeEvent.img" class="demo-video-placeholder" />
                <div class="simulation-shutter-overlay" :class="{ triggered: isShutterActive }"></div>
              </div>
              
              <div class="d-flex justify-space-between align-center mt-4 px-2">
                <v-btn class="btn-primary" @click="cycleEvent" :loading="isProcessing">
                  Process Next Violation
                  <v-icon icon="mdi-sync" class="ml-1"></v-icon>
                </v-btn>
                <div class="text-caption text-cyan font-weight-bold">Active: {{ activeEvent.eventName }}</div>
              </div>
            </div>
          </v-col>

          <v-col cols="12" md="5">
            <div class="glass-card pa-6 h-100 d-flex flex-column">
              <h3 class="text-white font-weight-bold mb-4" style="font-size: 1.15rem;">Violation Incident File</h3>
              
              <div class="d-flex flex-column gap-3 flex-grow-1">
                <div class="meta-row">
                  <span class="meta-label">Violation Category:</span>
                  <span class="meta-value text-error font-weight-bold text-uppercase">
                    {{ activeEvent.violationType }}
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Vehicle Type:</span>
                  <span class="meta-value text-white font-weight-bold">{{ activeEvent.vehicleType }}</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">ANPR Extraction:</span>
                  <span class="meta-value text-cyan font-weight-black font-family-monospace" style="font-size:1.1rem">
                    {{ activeEvent.plateText }}
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Evidence Capture Status:</span>
                  <span class="meta-value text-success font-weight-bold">
                    <v-icon icon="mdi-camera-check" size="14" class="mr-1"></v-icon>
                    SAVED & LOGGED
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Ticket status:</span>
                  <span class="meta-value text-white">
                    <v-chip size="small" color="error" class="font-weight-bold">AUTO CHALLAN ISSUED</v-chip>
                  </span>
                </div>

                <div class="log-terminal pa-3 mt-4 flex-grow-1">
                  <div class="log-title font-weight-bold text-caption text-grey mb-2">TRAFFIC ENFORCEMENT ENGINE RUN LOGS:</div>
                  <div class="log-content text-caption font-family-monospace">
                    <div class="text-grey">[01:19:10] Ingesting camera junction line coordinates</div>
                    <div class="text-purple">[01:19:11] AI: tracking node ID {{ activeEvent.trackId }} crossing forbidden line</div>
                    <div class="text-error font-weight-bold">[01:19:12] ALERT: {{ activeEvent.alertMsg }}</div>
                    <div class="text-cyan">[01:19:13] ANPR: matched plate "{{ activeEvent.plateText }}" with 98.4% confidence</div>
                    <div class="text-success">[01:19:14] Challan logged in central SQL traffic portal</div>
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
          <div class="section-label justify-center">System Capabilities</div>
          <h2 class="section-title text-white glow-text mb-4" style="font-size:2.3rem">Enforcement Capabilities</h2>
          <p class="section-subtitle max-w-600 mx-auto">Equipped with multi-task computer vision analytics to guarantee safety on highways and cities.</p>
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
        <h2 class="text-white font-weight-bold mb-4" style="font-size:1.8rem">Empower Road Safety Enforcement</h2>
        <p class="section-subtitle mb-8">Discuss deployment models for RTO portals, Municipal Control centers, or standalone highway installations.</p>
        <v-btn size="x-large" class="btn-primary px-8" @click="$router.push('/contact')">Consult a Traffic AI Specialist</v-btn>
      </v-container>
    </section>

    
  </div>
</template>

<script setup>
import { ref } from 'vue'
import dashboardImg from '../../assets/projects/fleet_erp.png'


// Import simulation assets
import imgHighway from '../../assets/projects/anpr_system.png'
import imgFleet from '../../assets/projects/fleet_erp.png'

const isProcessing = ref(false)
const isShutterActive = ref(false)
const activeIndex = ref(0)

const highlights = [
  {
    icon: 'mdi-alert-octagon',
    title: 'Multi-Violation Tracking',
    desc: 'Simultaneously monitors wrong-side driving, red-light jumping, helmet violations, and speed violations.'
  },
  {
    icon: 'mdi-camera-outline',
    title: 'Evidence-Locked Snapshots',
    desc: 'Automatically extracts and caches incident image snapshots alongside RTO-linked vehicle plate details.'
  },
  {
    icon: 'mdi-receipt-text-clock',
    title: 'Automated E-Challans',
    desc: 'Integrates into municipal databases to issue tickets instantly with timestamp logs, GPS info, and image links.'
  }
]

const mockEvents = [
  {
    eventName: 'Wrong-Side Driving Detected',
    img: imgHighway,
    violationType: 'WRONG-SIDE DRIVING',
    vehicleType: 'SEDAN CAR',
    plateText: 'TS09PA2070',
    trackId: '408',
    alertMsg: 'Vehicle driving against designated lane flow direction!',
    objects: [
      { id: 1, x: 80, y: 100, w: 140, h: 90, label: 'Wrong-Side [99.1%]', labelW: 110, type: 'alert' }
    ]
  },
  {
    eventName: 'No-Helmet Safety Violation',
    img: imgFleet,
    violationType: 'HELMET VIOLATION',
    vehicleType: 'MOTORCYCLE',
    plateText: 'KA51MD9004',
    trackId: '412',
    alertMsg: 'Rider detected riding motorcycle without safety helmet!',
    objects: [
      { id: 1, x: 140, y: 70, w: 80, h: 120, label: 'No Helmet [98.4%]', labelW: 100, type: 'alert' }
    ]
  },
  {
    eventName: 'Red-Light Crossing Detection',
    img: imgHighway,
    violationType: 'RED-LIGHT VIOLATION',
    vehicleType: 'DELIVERY JEEP',
    plateText: 'MH02BY3003',
    trackId: '415',
    alertMsg: 'Vehicle crossed stop-line coordinates during RED signal!',
    objects: [
      { id: 1, x: 150, y: 90, w: 160, h: 100, label: 'Stop-Line Violation [97%]', labelW: 130, type: 'alert' }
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
    icon: 'mdi-arrow-right-bold-hexagon-outline',
    title: 'Wrong-Side Traffic Detection',
    desc: 'Analyzes vehicle directional vectors to detect cars and motorcycles travelling opposite to the traffic flow lane.'
  },
  {
    icon: 'mdi-traffic-light-outline',
    title: 'Red-Light Intersection Crossing',
    desc: 'Integrates with signal phase controllers to automatically flag vehicles that breach stop-line zones.'
  },
  {
    icon: 'mdi-human-male-board',
    title: 'Helmet & Triple Riding Checks',
    desc: 'Classifies riders on two-wheelers, flags helmet compliance, and counts passenger seats in real time.'
  },
  {
    icon: 'mdi-speedometer',
    title: 'Over-Speeding Estimation',
    desc: 'Computes velocity by analyzing cross-frame distance timelines over marked lane zones, issuing alarms.'
  },
  {
    icon: 'mdi-camera-iris',
    title: 'Integrated ANPR System',
    desc: 'Directly reads vehicle plates under all conditions (night/rain) and registers them with RTO databases.'
  },
  {
    icon: 'mdi-file-document-edit-outline',
    title: 'Central Reporting Panel',
    desc: 'Admin dashboard to check statistics, filters, export logs in XLS/PDF, and monitor stream health status.'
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
