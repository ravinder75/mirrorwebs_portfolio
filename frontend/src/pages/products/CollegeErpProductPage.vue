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
            <div class="section-label">Educational Intelligence Platform</div>
            <h1 class="hero-title text-white mb-4">
              AI-Based College ERP<br>
              <span class="glow-text">& Student Management</span>
            </h1>
            <p class="section-subtitle mb-8" style="font-size:1.08rem; max-width: 650px; line-height:1.75;">
              An integrated educational management platform designed for colleges and universities. Provides separate dashboards for students, faculty, and administrators to manage attendance, fees, exams, and use AI analytics for learning improvement.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="large" class="btn-primary px-8" height="48" @click="scrollToDemo">
                View Admin Dashboard Simulator
              </v-btn>
              <v-btn size="large" class="btn-outline px-8" height="48" @click="$router.push('/contact')">
                Request Deployment
              </v-btn>
            </div>
          </v-col>
          <v-col cols="12" lg="5" class="d-none d-lg-block">
            <div class="hero-image-wrap">
              <img :src="dashboardImg" class="hero-product-img" alt="College ERP Dashboard" />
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
          <div class="section-label justify-center">Student AI Analytics Dashboard</div>
          <h2 class="section-title text-white glow-text mb-3" style="font-size:2.2rem">ERP Insights Simulator</h2>
          <p class="section-subtitle max-w-600 mx-auto">Click "Load Next Profile" to simulate AI analytics identifying student performance trends, attendance risks, and automated recommendations.</p>
        </div>

        <v-row justify="center">
          <v-col cols="12" md="7">
            <div class="glass-card demo-feed-card pa-4 relative overflow-hidden">
              <div class="video-simulation-wrap" style="background: rgba(10, 15, 40, 0.8);">
                <!-- SVG-based overlay mimicking a UI -->
                <svg class="surveillance-overlay" viewBox="0 0 400 240">
                  <!-- Header bar -->
                  <rect x="0" y="0" width="400" height="40" fill="rgba(0,0,0,0.5)" />
                  <text x="20" y="24" fill="rgba(0,229,255,0.9)" font-size="10" font-family="monospace">MIRRORWEBS COLLEGE ERP</text>
                  <text x="320" y="24" fill="rgba(255,255,255,0.6)" font-size="9" font-family="monospace">ADMIN PORTAL</text>

                  <!-- Body UI layout -->
                  <rect x="20" y="60" width="100" height="100" rx="8" fill="rgba(0, 229, 255, 0.05)" stroke="#00E5FF" stroke-width="1" />
                  <circle cx="70" cy="110" r="30" fill="rgba(124, 77, 255, 0.2)" stroke="#7C4DFF" stroke-width="2" />
                  <text x="70" y="114" fill="#fff" font-size="12" font-weight="bold" font-family="monospace" text-anchor="middle">{{ activeProfile.gradeAvg }}</text>

                  <rect x="140" y="60" width="240" height="45" rx="4" fill="rgba(255,255,255,0.02)" stroke="rgba(255,255,255,0.1)" stroke-width="1" />
                  <text x="150" y="76" fill="#fff" font-size="10" font-family="sans-serif" font-weight="bold">{{ activeProfile.name }}</text>
                  <text x="150" y="94" fill="#00E5FF" font-size="8" font-family="sans-serif">{{ activeProfile.course }} | Year {{ activeProfile.year }}</text>
                  
                  <rect x="140" y="115" width="240" height="45" rx="4" fill="rgba(255,255,255,0.02)" stroke="rgba(255,255,255,0.1)" stroke-width="1" />
                  <text x="150" y="131" fill="#fff" font-size="9" font-family="sans-serif">Attendance Overview:</text>
                  
                  <!-- Progress Bar -->
                  <rect x="150" y="142" width="220" height="6" rx="3" fill="rgba(255,255,255,0.1)" />
                  <rect x="150" y="142" :width="activeProfile.attendanceW" height="6" rx="3" :fill="activeProfile.attendanceColor" />

                  <!-- Alert Box -->
                  <rect x="20" y="180" width="360" height="40" rx="4" :fill="activeProfile.alertBg" />
                  <text x="35" y="204" :fill="activeProfile.alertColor" font-size="9" font-family="sans-serif" font-weight="bold">
                    {{ activeProfile.alertText }}
                  </text>
                </svg>
                <div class="simulation-shutter-overlay" :class="{ triggered: isShutterActive }"></div>
              </div>
              
              <div class="d-flex justify-space-between align-center mt-4 px-2">
                <v-btn class="btn-primary" @click="cycleProfile" :loading="isProcessing">
                  Load Next Profile
                  <v-icon icon="mdi-sync" class="ml-1"></v-icon>
                </v-btn>
                <div class="text-caption text-cyan font-weight-bold">Status: Synchronized</div>
              </div>
            </div>
          </v-col>

          <v-col cols="12" md="5">
            <div class="glass-card pa-6 h-100 d-flex flex-column">
              <h3 class="text-white font-weight-bold mb-4" style="font-size: 1.15rem;">Student AI Insights</h3>
              
              <div class="d-flex flex-column gap-3 flex-grow-1">
                <div class="meta-row">
                  <span class="meta-label">Registration ID:</span>
                  <span class="meta-value text-white font-weight-bold font-family-monospace">
                    {{ activeProfile.regId }}
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Overall Attendance:</span>
                  <span class="meta-value font-weight-bold" :style="{ color: activeProfile.attendanceColor }">
                    {{ activeProfile.attendancePct }}%
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Fee Payment Status:</span>
                  <span class="meta-value font-weight-bold" :class="activeProfile.feeClass">
                    {{ activeProfile.feeStatus }}
                  </span>
                </div>
                <div class="meta-row">
                  <span class="meta-label">Academic Risk Level:</span>
                  <span class="meta-value text-white">
                    <v-chip size="small" :color="activeProfile.riskColor" class="font-weight-bold">{{ activeProfile.riskLevel }}</v-chip>
                  </span>
                </div>

                <div class="log-terminal pa-3 mt-4 flex-grow-1">
                  <div class="log-title font-weight-bold text-caption text-grey mb-2">AI ANALYTICS LOG:</div>
                  <div class="log-content text-caption font-family-monospace">
                    <div class="text-grey">[09:00:01] Fetching semester grade trends...</div>
                    <div class="text-purple">[09:00:02] Analyzing class absenteeism patterns</div>
                    <div class="text-cyan">[09:00:03] Generating personalized intervention plan</div>
                    <div class="font-weight-bold mt-2" :style="{ color: activeProfile.alertColor }">
                      > {{ activeProfile.recommendation }}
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
          <div class="section-label justify-center">System Modules</div>
          <h2 class="section-title text-white glow-text mb-4" style="font-size:2.3rem">ERP Platform Features</h2>
          <p class="section-subtitle max-w-600 mx-auto">A unified suite to manage the entire educational lifecycle, seamlessly tying together departments and data.</p>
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
        <h2 class="text-white font-weight-bold mb-4" style="font-size:1.8rem">Modernize Your Institution</h2>
        <p class="section-subtitle mb-8">Discuss white-labeled campus deployment, cloud hosting, and mobile app integration.</p>
        <v-btn size="x-large" class="btn-primary px-8" @click="$router.push('/contact')">Schedule an ERP Demo</v-btn>
      </v-container>
    </section>

    
  </div>
</template>

<script setup>
import { ref } from 'vue'
import dashboardImg from '../../assets/projects/e_office.png'


const isProcessing = ref(false)
const isShutterActive = ref(false)
const activeIndex = ref(0)

const highlights = [
  {
    icon: 'mdi-monitor-dashboard',
    title: 'Role-Based Portals',
    desc: 'Dedicated web and mobile interfaces for students, parents, faculty, and management for customized experiences.'
  },
  {
    icon: 'mdi-brain',
    title: 'AI Academic Analytics',
    desc: 'Identifies underperforming students and flags attendance dropout risks before the end of the semester.'
  },
  {
    icon: 'mdi-cash-multiple',
    title: 'Automated Fee Management',
    desc: 'Handles fee structures, tracks pending dues, generates invoices, and integrates with online payment gateways.'
  }
]

const mockProfiles = [
  {
    regId: 'CS2026-8041',
    name: 'Aisha Rahman',
    course: 'B.Tech Computer Science',
    year: '3',
    gradeAvg: 'A',
    attendancePct: 92,
    attendanceW: 202, // ~92% of 220
    attendanceColor: '#00E5FF',
    feeStatus: 'PAID IN FULL',
    feeClass: 'text-success',
    riskLevel: 'LOW RISK',
    riskColor: 'success',
    alertBg: 'rgba(0, 229, 255, 0.08)',
    alertColor: '#00E5FF',
    alertText: '✓ Top 10% Academic Standing. Eligible for Honors track.',
    recommendation: 'Recommend for advanced research seminar based on consistent high grades.'
  },
  {
    regId: 'ME2025-2019',
    name: 'Rohan Deshmukh',
    course: 'B.Tech Mechanical Eng',
    year: '4',
    gradeAvg: 'C+',
    attendancePct: 68,
    attendanceW: 149, // ~68% of 220
    attendanceColor: '#FF9800',
    feeStatus: 'PENDING LATE FEE',
    feeClass: 'text-warning',
    riskLevel: 'MEDIUM RISK',
    riskColor: 'warning',
    alertBg: 'rgba(255, 152, 0, 0.08)',
    alertColor: '#FF9800',
    alertText: '⚠ Attendance below 75% threshold in 3 core subjects.',
    recommendation: 'Trigger automated warning SMS to parents regarding low attendance.'
  },
  {
    regId: 'BBA2027-1055',
    name: 'Kabir Singh',
    course: 'Bachelor of Business Admin',
    year: '2',
    gradeAvg: 'D',
    attendancePct: 45,
    attendanceW: 99, // ~45% of 220
    attendanceColor: '#FF5252',
    feeStatus: 'DEFAULTED',
    feeClass: 'text-error',
    riskLevel: 'HIGH RISK (DROPOUT)',
    riskColor: 'error',
    alertBg: 'rgba(255, 82, 82, 0.08)',
    alertColor: '#FF5252',
    alertText: '✕ Critical Dropout Risk Detected! Failing 4 mid-term exams.',
    recommendation: 'Schedule immediate mandatory faculty counseling session.'
  }
]

const activeProfile = ref(mockProfiles[0])

const scrollToDemo = () => {
  const el = document.getElementById('demo-section')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const cycleProfile = () => {
  isProcessing.value = true
  isShutterActive.value = true
  setTimeout(() => {
    isShutterActive.value = false
  }, 250)
  
  setTimeout(() => {
    activeIndex.value = (activeIndex.value + 1) % mockProfiles.length
    activeProfile.value = mockProfiles[activeIndex.value]
    isProcessing.value = false
  }, 850)
}

const features = [
  {
    icon: 'mdi-account-group-outline',
    title: 'Student Information System',
    desc: 'Centralized database holding student demographics, enrollment history, disciplinary records, and health data.'
  },
  {
    icon: 'mdi-calendar-clock-outline',
    title: 'Timetable & Scheduling',
    desc: 'Conflict-free automatic timetable generation for classes, labs, and faculty allocations across departments.'
  },
  {
    icon: 'mdi-file-document-edit-outline',
    title: 'Examination Management',
    desc: 'End-to-end exam planning, hall ticket generation, digital grading uploads, and final report card printing.'
  },
  {
    icon: 'mdi-bus-school',
    title: 'Transport & Hostel Allocation',
    desc: 'Manage campus fleets, assign bus routes, track GPS location, and oversee dormitory room allocations.'
  },
  {
    icon: 'mdi-message-badge-outline',
    title: 'Communication & Alerts',
    desc: 'Built-in messaging system to broadcast emergency alerts, holiday notices, and exam schedules via App, SMS, and Email.'
  },
  {
    icon: 'mdi-chart-bar',
    title: 'Accreditation Reporting',
    desc: 'Automatically compile data formats required by NAAC, NBA, and other educational regulatory bodies instantly.'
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
.text-warning { color: #FF9800 !important; }
.text-error { color: #FF5252 !important; }

.gap-4 { gap: 16px; }
.py-24 { padding-top: 96px !important; padding-bottom: 96px !important; }
</style>
