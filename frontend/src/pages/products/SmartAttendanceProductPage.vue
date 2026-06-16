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
            <div class="section-label">Enterprise Biometrics</div>
            <h1 class="hero-title text-white mb-4">
              AI Smart Attendance<br>
              <span class="glow-text">& Face Biometrics</span>
            </h1>
            <p class="section-subtitle mb-8" style="font-size:1.08rem; max-width: 650px; line-height:1.75;">
              An intelligent employee and student attendance platform that automatically recognizes faces from CCTV cameras or webcams, marking records in real time and managing visitor access perimeters.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="large" class="btn-primary px-8" height="48" @click="scrollToDemo">
                View Attendance Simulator
              </v-btn>
              <v-btn size="large" class="btn-outline px-8" height="48" @click="$router.push('/contact')">
                Request Integration
              </v-btn>
            </div>
          </v-col>
          <v-col cols="12" lg="5" class="d-none d-lg-block">
            <div class="hero-image-wrap">
              <img :src="dashboardImg" class="hero-product-img" alt="Smart Attendance Dashboard" />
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
          <div class="section-label justify-center">Real-Time Verification</div>
          <h2 class="section-title text-white glow-text mb-3" style="font-size:2.2rem">Biometric Feed Simulator</h2>
          <p class="section-subtitle max-w-600 mx-auto">Click "Mark Next Subject" to simulate the system scanning employee faces, fetching matching profiles, and writing clock-in database records.</p>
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
                    <circle :cx="obj.cx" :cy="obj.cy" :r="obj.r" fill="none" :stroke="obj.type === 'alert' ? '#FF5252' : '#7C4DFF'" stroke-width="1.5" stroke-dasharray="4 2" />
                    <rect :x="obj.cx - obj.r" :y="obj.cy - obj.r - 14" :width="obj.labelW" height="14" :fill="obj.type === 'alert' ? '#FF5252' : '#7C4DFF'" />
                    <text :x="obj.cx - obj.r + 3" :y="obj.cy - obj.r - 4" fill="white" font-size="8" font-weight="bold" font-family="monospace">{{ obj.label }}</text>
                  </g>

                  <!-- Status Bar -->
                  <text x="20" y="30" fill="rgba(255,255,255,0.7)" font-size="10" font-family="monospace">CAMERA: ACCESS_PORTAL_01</text>
                  <text x="320" y="30" fill="rgba(0,229,255,0.8)" font-size="9" font-family="monospace">FPS: 30.00</text>
                </svg>
                <img :src="activeEvent.img" class="demo-video-placeholder" />
                <div class="simulation-shutter-overlay" :class="{ triggered: isShutterActive }"></div>
              </div>
              
              <div class="d-flex justify-space-between align-center mt-4 px-2">
                <v-btn class="btn-primary" @click="cycleEvent" :loading="isProcessing">
                  Mark Next Subject
                  <v-icon icon="mdi-sync" class="ml-1"></v-icon>
                </v-btn>
                <div class="text-caption text-cyan font-weight-bold">Active: {{ activeEvent.eventName }}</div>
              </div>
            </div>
          </v-col>

          <v-col cols="12" md="5">
            <div class="glass-card pa-6 h-100 d-flex flex-column">
              <h3 class="text-white font-weight-bold mb-4" style="font-size: 1.15rem;">Biometric Log Entry</h3>
              
              <div class="d-flex flex-column gap-3 flex-grow-1">
                <div class="meta-row">
                  <span class="meta-label">Employee Subject:</span>
                  <span class="meta-value text-white font-weight-bold">
                    {{ activeEvent.subjectName }}
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Department:</span>
                  <span class="meta-value text-cyan font-weight-bold">{{ activeEvent.department }}</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Face Match Score:</span>
                  <span class="meta-value text-white font-family-monospace">{{ activeEvent.matchScore }}%</span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Access control status:</span>
                  <span class="meta-value">
                    <span v-if="activeEvent.alertTriggered" class="text-error font-weight-bold">
                      <v-icon icon="mdi-account-cancel" color="error" size="16" class="mr-1"></v-icon>
                      ACCESS DENIED
                    </span>
                    <span v-else class="text-success font-weight-bold">
                      <v-icon icon="mdi-account-check" color="success" size="16" class="mr-1"></v-icon>
                      CLOCK-IN MARKED
                    </span>
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Record timestamp:</span>
                  <span class="meta-value text-cyan font-family-monospace">{{ activeEvent.time }}</span>
                </div>

                <div class="log-terminal pa-3 mt-4 flex-grow-1">
                  <div class="log-title font-weight-bold text-caption text-grey mb-2">BIOMETRIC RUN LOGS:</div>
                  <div class="log-content text-caption font-family-monospace">
                    <div class="text-grey">[{{ activeEvent.time }}] Camera capture: face box bound mapped</div>
                    <div class="text-purple">[{{ activeEvent.time }}] Vector extraction: 512 facial keypoints matches</div>
                    <div v-if="activeEvent.alertTriggered" class="text-error font-weight-bold">
                      [{{ activeEvent.time }}] WARNING: Unknown face matched! Access blocked.
                    </div>
                    <div v-else class="text-success">
                      [{{ activeEvent.time }}] Access Granted: marked profile {{ activeEvent.subjectName }}
                    </div>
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
          <h2 class="section-title text-white glow-text mb-4" style="font-size:2.3rem">Attendance Features</h2>
          <p class="section-subtitle max-w-600 mx-auto">Enterprise attendance logging designed to eliminate badge fraud and track exit and entry timelines.</p>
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
        <h2 class="text-white font-weight-bold mb-4" style="font-size:1.8rem">Upgrade Your Attendance Infrastructure</h2>
        <p class="section-subtitle mb-8">Discuss deployment models for secure doors, gates, corporate lobbies, or educational campuses.</p>
        <v-btn size="x-large" class="btn-primary px-8" @click="$router.push('/contact')">Consult an Attendance Architect</v-btn>
      </v-container>
    </section>

    
  </div>
</template>

<script setup>
import { ref } from 'vue'
import dashboardImg from '../../assets/projects/e_office.png'


// Import simulation assets
import imgOffice from '../../assets/projects/e_office.png'
import imgTeam from '../../assets/projects/enterprise_hrms.png'

const isProcessing = ref(false)
const isShutterActive = ref(false)
const activeIndex = ref(0)

const highlights = [
  {
    icon: 'mdi-face-recognition',
    title: 'Facial Identification',
    desc: 'Instantly clocks employees in/out as they pass CCTV cameras without requiring manual card scans.'
  },
  {
    icon: 'mdi-security',
    title: 'Access Control Link',
    desc: 'Integrated relays automatically open security turnstiles, gates, or lobby barriers for verified staff.'
  },
  {
    icon: 'mdi-chart-line',
    title: 'Live Visitor Analytics',
    desc: 'Tracks unknown visitors, registers arrival counts, and displays occupancy curves on local panels.'
  }
]

const mockEvents = [
  {
    eventName: 'Employee Clock-In Verified',
    img: imgOffice,
    subjectName: 'Priya Sharma',
    department: 'OPERATIONS HEAD',
    matchScore: '99.7',
    time: '09:02:14',
    alertTriggered: false,
    objects: [
      { id: 1, cx: 180, cy: 110, r: 40, label: 'Priya Sharma [99%]', labelW: 115, type: 'normal' }
    ]
  },
  {
    eventName: 'Security Entry Access Granted',
    img: imgOffice,
    subjectName: 'Rahul Patel',
    department: 'SOFTWARE ENGINEERING',
    matchScore: '99.2',
    time: '09:05:41',
    alertTriggered: false,
    objects: [
      { id: 1, cx: 200, cy: 100, r: 35, label: 'Rahul Patel [99%]', labelW: 115, type: 'normal' }
    ]
  },
  {
    eventName: 'Unknown Person Warning Alert',
    img: imgTeam,
    subjectName: 'UNKNOWN FACE',
    department: 'UNREGISTERED VISITOR',
    matchScore: '12.4',
    time: '09:07:05',
    alertTriggered: true,
    objects: [
      { id: 1, cx: 160, cy: 110, r: 45, label: 'UNKNOWN ALERT!', labelW: 100, type: 'alert' }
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
    icon: 'mdi-badge-account-outline',
    title: 'Automatic Biometric In/Out',
    desc: 'Recognizes faces on the move, logging arrival times and departure logs to prevent buddy punching.'
  },
  {
    icon: 'mdi-account-cancel-outline',
    title: 'Unknown Person Alerts',
    desc: 'Instantly identifies when an unregistered face attempts to pass high-security office gateways.'
  },
  {
    icon: 'mdi-account-details-outline',
    title: 'Visitor Profile Management',
    desc: 'Quickly registers walk-in visitors via receptionist tablet, providing temporary security clearing tags.'
  },
  {
    icon: 'mdi-camera-switch-outline',
    title: 'Multi-Camera Feed Sync',
    desc: 'Simultaneously connects into multiple office corridor or factory gate RTSP camera installations.'
  },
  {
    icon: 'mdi-file-chart-outline',
    title: 'Analytics Reports',
    desc: 'Allows HR managers to filter by late entries, absent lists, or generate daily CSV and PDF worksheets.'
  },
  {
    icon: 'mdi-bell-ring-outline',
    title: 'Instant Email & Push Alerts',
    desc: 'Issues automated notifications to security guards when an access control breach is triggered.'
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
