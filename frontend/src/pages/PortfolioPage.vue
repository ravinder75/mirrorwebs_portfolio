<template>
  <div class="portfolio-page pb-16">
    <!-- HERO SECTION -->
    <section class="page-hero hero-viewport">
      <div class="hero-bg-image" :style="{ backgroundImage: `url(${portfolioBg})` }"></div>
      <div class="hero-radial-overlay"></div>
      <div class="hero-grid-perspective"></div>
      
      <!-- Glowing Orbs -->
      <div class="orb orb-blue"></div>
      <div class="orb orb-purple"></div>

      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center mb-3">PROVEN SUCCESS</div>
        <h1 class="hero-title text-white mb-6">
          Our <span class="glow-text text-gradient">Portfolio</span>
        </h1>
        <p class="hero-subtext text-grey mx-auto">
          Explore some of our key engineering deployments, custom enterprise ERPs, and cloud automation networks.
        </p>
      </v-container>
    </section>

    <!-- PORTFOLIO DETAILS -->
    <section class="py-16">
      <v-container style="max-width:1200px">
        <!-- Gov Projects -->
        <div class="mb-20">
          <h2 class="text-h3 font-weight-bold text-white mb-10 text-center position-relative">
            Government Projects
            <div class="header-underline"></div>
          </h2>
          <v-row>
            <v-col cols="12" md="6" v-for="p in govProjects" :key="p.title" class="mb-6">
              <div 
                class="glass-card project-card pa-8 h-100 d-flex flex-column justify-space-between position-relative overflow-hidden" 
                :style="{ backgroundImage: 'url(' + p.images[0].src + ')' }"
                @click="openProjectDetails(p)"
              >
                <!-- Gradient Overlay -->
                <div class="card-overlay"></div>
                
                <div class="card-gradient-indicator" :style="{ background: 'linear-gradient(90deg, ' + p.color + ', transparent)' }"></div>
                
                <div style="position: relative; z-index: 5;">
                  <div class="d-flex align-center justify-space-between mb-4">
                    <span class="text-overline text-uppercase font-weight-bold" :style="{ color: p.color }">{{ p.category }}</span>
                    <v-icon :icon="p.icon" :color="p.color" size="24"></v-icon>
                  </div>
                  <h3 class="text-h5 text-white font-weight-bold mb-2">{{ p.title }}</h3>
                  <div class="text-caption font-weight-bold mb-4" style="color: rgba(255,255,255,0.4)">CLIENT: {{ p.client }}</div>
                  <p class="text-grey mb-6" style="line-height:1.6; font-size:0.95rem;">{{ p.desc }}</p>
                </div>
                <div style="position: relative; z-index: 5;">
                  <v-btn variant="text" :color="p.color" class="px-0 font-weight-bold" style="text-transform:none;">
                    Show Details <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon>
                  </v-btn>
                </div>
              </div>
            </v-col>
          </v-row>
        </div>

        <!-- Corporate Success Stories -->
        <div class="mb-20">
          <h2 class="text-h3 font-weight-bold text-white mb-10 text-center position-relative">
            Other Success Stories
            <div class="header-underline"></div>
          </h2>
          <v-row>
            <v-col cols="12" md="6" lg="4" v-for="p in otherProjects" :key="p.title" class="mb-6">
              <div 
                class="glass-card project-card pa-8 h-100 d-flex flex-column justify-space-between position-relative overflow-hidden" 
                :style="{ backgroundImage: 'url(' + p.images[0].src + ')' }"
                @click="openProjectDetails(p)"
              >
                <!-- Gradient Overlay -->
                <div class="card-overlay"></div>
                
                <div class="card-gradient-indicator" :style="{ background: 'linear-gradient(90deg, ' + p.color + ', transparent)' }"></div>
                
                <div style="position: relative; z-index: 5;">
                  <div class="d-flex align-center justify-space-between mb-4">
                    <span class="text-overline text-uppercase font-weight-bold" :style="{ color: p.color }">{{ p.category }}</span>
                    <v-icon :icon="p.icon" :color="p.color" size="24"></v-icon>
                  </div>
                  <h3 class="text-h5 text-white font-weight-bold mb-4">{{ p.title }}</h3>
                  <p class="text-grey mb-6" style="line-height:1.6; font-size:0.95rem;">{{ p.desc }}</p>
                </div>
                <div style="position: relative; z-index: 5;">
                  <v-btn variant="text" :color="p.color" class="px-0 font-weight-bold" style="text-transform:none;">
                    Show Case Study <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon>
                  </v-btn>
                </div>
              </div>
            </v-col>
          </v-row>
        </div>
      </v-container>
    </section>

    <!-- PROJECT DETAIL MODAL DIALOG -->
    <v-dialog v-model="dialogOpen" max-width="850" transition="dialog-bottom-transition" class="project-details-dialog">
      <div v-if="activeProject" class="glass-card project-modal pa-8 position-relative overflow-hidden">
        <!-- Colored Indicator Border at Top -->
        <div class="card-gradient-indicator" :style="{ background: 'linear-gradient(90deg, ' + activeProject.color + ', #7C4DFF)' }"></div>

        <!-- Close Button -->
        <v-btn icon="mdi-close" variant="text" color="white" class="close-btn" @click="dialogOpen = false"></v-btn>

        <!-- Category & Title -->
        <div class="mb-6">
          <span class="text-overline text-uppercase font-weight-bold" :style="{ color: activeProject.color }">
            {{ activeProject.category }}
          </span>
          <h2 class="text-h4 text-white font-weight-bold mt-1 mb-2">{{ activeProject.title }}</h2>
          <div v-if="activeProject.client" class="text-caption font-weight-bold text-grey">
            CLIENT PARTNER: <span class="text-white">{{ activeProject.client }}</span>
          </div>
        </div>

        <v-row>
          <v-col cols="12" md="7">
            <h4 class="text-subtitle-1 text-white font-weight-bold mb-3">Project Overview</h4>
            <p class="text-grey mb-6" style="line-height: 1.7; font-size: 0.95rem;">
              {{ activeProject.longDesc || activeProject.desc }}
            </p>

            <h4 class="text-subtitle-1 text-white font-weight-bold mb-3">Key Highlights & Architecture</h4>
            <ul class="highlights-list mb-6">
              <li v-for="highlight in activeProject.highlights" :key="highlight" class="text-grey mb-2 d-flex align-start">
                <v-icon icon="mdi-check-circle-outline" :color="activeProject.color" size="18" class="mr-2 mt-1"></v-icon>
                <span>{{ highlight }}</span>
              </li>
            </ul>
          </v-col>

          <v-col cols="12" md="5">
            <h4 class="text-subtitle-1 text-white font-weight-bold mb-3">Project Screenshots / Diagrams</h4>
            
            <!-- Dynamic Image & Placeholder Section -->
            <div class="image-gallery-container">
              <v-row class="g-2">
                <!-- If the project has real images, render them here. Otherwise show high-fidelity futuristic mockup spots. -->
                <v-col cols="12" v-for="(img, idx) in activeProject.images" :key="idx">
                  <div v-if="img.src" class="gallery-image-wrap rounded-lg overflow-hidden position-relative border-glass">
                    <v-img :src="img.src" cover height="140" class="gallery-img"></v-img>
                    <div class="image-overlay pa-2 d-flex align-end">
                      <span class="text-caption text-white font-weight-bold">{{ img.caption }}</span>
                    </div>
                  </div>
                  <!-- Futuristic Interactive Placeholder -->
                  <div v-else class="gallery-placeholder d-flex flex-column align-center justify-center pa-6 rounded-lg text-center position-relative">
                    <div class="glow-orb-mini" :style="{ background: activeProject.color }"></div>
                    <v-icon icon="mdi-image-plus" :color="activeProject.color" size="32" class="mb-2"></v-icon>
                    <span class="text-caption text-white font-weight-bold mb-1">{{ img.caption || 'Future Screenshot Placeholder' }}</span>
                    <span class="text-grey" style="font-size:0.68rem;">Replace with real system interface visual</span>
                  </div>
                </v-col>
              </v-row>
            </div>
          </v-col>
        </v-row>

        <!-- Footer Action -->
        <div class="d-flex justify-end mt-8 pt-4" style="border-top: 1px solid rgba(255, 255, 255, 0.08);">
          <v-btn color="grey" variant="text" class="mr-4" @click="dialogOpen = false">Close</v-btn>
          <v-btn :style="{ background: activeProject.color, color: '#07091a' }" class="font-weight-bold px-6" @click="$router.push('/contact')">
            Inquire About Similar Architecture
          </v-btn>
        </div>
      </div>
    </v-dialog>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import portfolioBg from '../assets/hero/portfolio.png'

import fleetErpImg from '../assets/projects/fleet_erp.png'
import enterpriseHrmsImg from '../assets/projects/enterprise_hrms.png'
import autoFuelImg from '../assets/projects/auto_fuel.png'
import anprSystemImg from '../assets/projects/anpr_system.png'
import constructionErpImg from '../assets/projects/construction_erp.png'
import legalSysImg from '../assets/projects/legal_sys.png'
import eOfficeImg from '../assets/projects/e_office.png'
import ecommerceImg from '../assets/projects/ecommerce.png'
import smartHomeImg from '../assets/projects/smart_home.png'
import coreBankingImg from '../assets/projects/core_banking.png'
import healthTrackerImg from '../assets/projects/health_tracker.png'

const dialogOpen = ref(false)
const activeProject = ref(null)

const openProjectDetails = (project) => {
  activeProject.value = project
  dialogOpen.value = true
}

const govProjects = [
  {
    title: 'Fleet Management ERP',
    category: 'Government Logistics',
    client: 'Telangana State Police',
    desc: 'Comprehensive fleet management system for tracking, maintenance, and dispatch of police vehicles.',
    icon: 'mdi-truck-delivery-outline',
    color: '#00E5FF',
    longDesc: 'Our custom-engineered Fleet Management system delivers real-time asset tracking, predictive vehicle health maintenance, automated dispatch workflows, and dynamic log records tailored for large-scale police fleets. Built with resilient microservices architecture, it integrates directly with telemetry units to monitor vehicle usage parameters.',
    highlights: [
      'Real-time GPS tracking and live operational route visualization.',
      'Predictive engine warning diagnosis and service reminders.',
      'Seamless deployment matching state-wide police compliance guidelines.',
      'High-throughput system supporting thousands of active vehicles.'
    ],
    images: [
      { src: fleetErpImg, caption: 'Live Map Tracking Dashboard' }
    ]
  },
  {
    title: 'Auto Fuel Dispensing',
    category: 'IoT Solutions',
    client: 'Telangana State Police',
    desc: 'Automated fuel dispensing system integrated with fleet cards for transparent fuel management.',
    icon: 'mdi-gas-station',
    color: '#7C4DFF',
    longDesc: 'An advanced IoT solution designed to automate fuel dispensing loops. Operating on secure RFID/NFC chips embedded inside official vehicles, this system completely eradicates manual billing errors and optimizes fuel accountability logs for government accounts.',
    highlights: [
      'NFC/RFID hardware card authentication protocol integration.',
      'Instantaneous ledger synchronization with central police accounts.',
      'Tamper-proof smart hardware telemetry interfaces.',
      'Real-time alerts for irregular refuel logs or capacity deviations.'
    ],
    images: [
      { src: autoFuelImg, caption: 'Refueling Logs Terminal Screen' }
    ]
  },
  {
    title: 'Construction ERP',
    category: 'Government Infrastructure',
    client: 'TS Police Housing Corp',
    desc: 'End-to-end construction management ERP for monitoring housing projects, inventory, and finances.',
    icon: 'mdi-office-building',
    color: '#00E676',
    longDesc: 'A full-scale custom Enterprise Resource Planning platform configured to track housing project lifecycles. From raw material stock tracking, vendor procurement logs, bill clearing cycles, to project milestone inspections—everything is organized in a single secure system.',
    highlights: [
      'Automated milestone approval work-flows for site engineers.',
      'Multi-warehouse material stock tracking with warning triggers.',
      'Secure ledger audit capability for public accounting verification.',
      'Centralized admin dashboard showcasing completion percentages.'
    ],
    images: [
      { src: constructionErpImg, caption: 'Project Milestones & Timeline Gantt Chart' }
    ]
  },
  {
    title: 'Legal Management System',
    category: 'Enterprise Portal',
    client: 'TS Police Housing Corp',
    desc: 'Digital platform for managing legal cases, documentation, and court proceedings.',
    icon: 'mdi-scale-balance',
    color: '#FF9100',
    longDesc: 'A specialized case management workspace configured for legal departments. It automates case progression tracking, securely archives legal documentation with fine-grained access controls, and logs court hearing histories with intelligent scheduling notifications.',
    highlights: [
      'Document security architecture with role-based access permissions.',
      'Automated notification loops alerting lawyers about upcoming case dates.',
      'Comprehensive history log for past cases and decisions.',
      'Integrated text-searchable archive index for quick search queries.'
    ],
    images: [
      { src: legalSysImg, caption: 'Case Index Grid & Document Archive' }
    ]
  },
  {
    title: 'E-Office Solution',
    category: 'Admin Digitalization',
    client: 'TS Police Housing Corp',
    desc: 'Paperless office solution for file tracking, approvals, and inter-departmental communication.',
    icon: 'mdi-folder-account-outline',
    color: '#FF1744',
    longDesc: 'Our E-Office platform completely digitizes file movement inside corporate and government departments. It replaces traditional paper tracking loops with secure, digital workflows—allowing files to be signed, approved, and routed safely with complete history trails.',
    highlights: [
      'Encrypted digital signatures on corporate file operations.',
      'Traceable routing path logs preventing file misplacement.',
      'Custom approval workflows with priority routing configurations.',
      'Full mobile responsiveness for out-of-office administrative signs.'
    ],
    images: [
      { src: eOfficeImg, caption: 'Pending File Action Console' }
    ]
  }
]

const otherProjects = [
  {
    title: 'Enterprise HRMS',
    category: 'Enterprise App',
    desc: 'A comprehensive Human Resource Management System designed for modern organizations to manage the entire employee lifecycle.',
    icon: 'mdi-account-group-outline',
    color: '#00E5FF',
    longDesc: 'A powerful cloud-native Human Resource Management System. It coordinates onboarding, time-tracking, performance assessments, and custom benefits databases into a clean dashboard console.',
    highlights: [
      'Automated onboarding workflows with interactive document upload.',
      'Dynamic payroll calculation with built-in regional tax rules.',
      'Interactive team organization charts and skill tracking registries.'
    ],
    images: [
      { src: enterpriseHrmsImg, caption: 'Employee Profile Dashboard Layout' }
    ]
  },
  {
    title: 'ANPR System',
    category: 'AI & Surveillance',
    desc: 'Automatic Number Plate Recognition system for vehicle access control in gated communities and corporate offices.',
    icon: 'mdi-video-security',
    color: '#7C4DFF',
    longDesc: 'An intelligent Computer Vision application. Harnessing local video feed pipelines, it detects and records vehicle license plates instantly to manage gate actuators for authorized cars.',
    highlights: [
      '99.2% License plate recognition accuracy under diverse weather conditions.',
      'Actuator open loop integration with low-latency control logic.',
      'Automated vehicle block-list alerts and security audit logs.'
    ],
    images: [
      { src: anprSystemImg, caption: 'AI Cam Interface Feed Logs' }
    ]
  },
  {
    title: 'E-Commerce Platform',
    category: 'Web Development',
    desc: 'A full-featured e-commerce solution with real-time inventory management.',
    icon: 'mdi-cart-outline',
    color: '#00E676',
    longDesc: 'High-performance checkout engine and product display dashboard optimized for thousands of concurrent transactions with live stock adjustments.',
    highlights: [
      'Sub-second product catalog search responsiveness.',
      'Direct payment integration supporting multiple payment providers.',
      'Automated invoice generating loops and tracking status updates.'
    ],
    images: [
      { src: ecommerceImg, caption: 'Customer Checkout Flow Interface' }
    ]
  },
  {
    title: 'Smart Home App',
    category: 'Mobile & IoT',
    desc: 'IoT enabled mobile application for controlling smart home devices.',
    icon: 'mdi-home-automation',
    color: '#FF9100',
    longDesc: 'A secure mobile application that talks with local smart home sensors. Supports scheduling configurations and immediate smart switch overrides.',
    highlights: [
      'Ultra low-latency device control loop powered by WebSockets.',
      'Scene building templates allowing users to create routines.',
      'Advanced biometric app access settings.'
    ],
    images: [
      { src: smartHomeImg, caption: 'Device Control Matrix Screen' }
    ]
  },
  {
    title: 'Core Banking Solution',
    category: 'FinTech Stack',
    desc: 'A modern Core Banking System (CBS) for financial institutions.',
    icon: 'mdi-bank-transfer',
    color: '#FF1744',
    longDesc: 'A secure, scalable core transaction engine delivering double-entry financial ledger records, transaction auditability, and bank API loops.',
    highlights: [
      'Double-entry database verification rules.',
      'Strict multi-tenant security barriers matching banking regulations.',
      'Real-time transaction settlement modules.'
    ],
    images: [
      { src: coreBankingImg, caption: 'Transactional Ledger Screen' }
    ]
  },
  {
    title: 'Health Tracker',
    category: 'Product Engineering',
    desc: 'Wearable integration and health data analysis platform.',
    icon: 'mdi-heart-pulse',
    color: '#00E5FF',
    longDesc: 'A sophisticated wellness platform syncing with fitness trackers. Converts biosensor logs into helpful graphs detailing activity metrics.',
    highlights: [
      'Low-energy bluetooth sync loops with wearable units.',
      'Interactive health metrics charts.',
      'Secure data storage complying with health privacy standards.'
    ],
    images: [
      { src: healthTrackerImg, caption: 'Heart Rate & Steps Chart Console' }
    ]
  }
]
</script>

<style scoped>
.portfolio-page {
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

.header-underline {
  width: 50px;
  height: 3px;
  background: linear-gradient(90deg, #00E5FF, #7C4DFF);
  margin: 12px auto 0;
  border-radius: 1.5px;
}

/* Project Card */
.project-card {
  border: 1px solid rgba(255,255,255,0.05);
  transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
  cursor: pointer;
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}
.project-card:hover {
  transform: translateY(-6px);
  border-color: rgba(255, 255, 255, 0.15);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.6);
}
.card-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(7, 9, 26, 0.45) 0%, rgba(7, 9, 26, 0.88) 100%);
  z-index: 1;
  transition: background 0.3s ease;
}
.project-card:hover .card-overlay {
  background: linear-gradient(180deg, rgba(7, 9, 26, 0.3) 0%, rgba(7, 9, 26, 0.82) 100%);
}
.card-gradient-indicator {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  opacity: 0.15;
  z-index: 6;
  transition: opacity 0.3s ease;
}
.project-card:hover .card-gradient-indicator {
  opacity: 1;
}

/* Dialog & Modal Details */
.project-modal {
  background: rgba(10, 14, 35, 0.94) !important;
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 20px !important;
}
.close-btn {
  position: absolute;
  top: 16px;
  right: 16px;
  z-index: 10;
}
.highlights-list {
  list-style: none;
  padding-left: 0;
}

/* Image gallery placeholder style */
.image-gallery-container {
  max-height: 400px;
  overflow-y: auto;
}
.gallery-image-wrap {
  border: 1px solid rgba(255,255,255,0.08);
}
.gallery-img {
  filter: brightness(0.85);
  transition: filter 0.3s ease;
}
.gallery-image-wrap:hover .gallery-img {
  filter: brightness(1);
}
.image-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: linear-gradient(0deg, rgba(0,0,0,0.85) 0%, transparent 100%);
}
.gallery-placeholder {
  background: rgba(255, 255, 255, 0.02);
  border: 1px dashed rgba(255, 255, 255, 0.15);
  min-height: 140px;
  transition: all 0.3s ease;
  overflow: hidden;
}
.gallery-placeholder:hover {
  border-color: rgba(255, 255, 255, 0.3);
  background: rgba(255, 255, 255, 0.03);
}
.glow-orb-mini {
  position: absolute;
  width: 80px;
  height: 80px;
  border-radius: 50%;
  filter: blur(35px);
  opacity: 0.1;
  pointer-events: none;
}
</style>