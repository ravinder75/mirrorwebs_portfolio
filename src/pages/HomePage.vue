<template>
  <div class="home-page pb-16">
    <!-- HERO SECTION -->
    <section class="page-hero hero-viewport">
      <!-- Background Cyber-tech elements -->
      <div class="hero-radial-overlay"></div>
      <div class="hero-grid-perspective"></div>
      
      <!-- Glowing Orbs -->
      <div class="orb orb-blue"></div>
      <div class="orb orb-purple"></div>
      
      <v-container style="max-width: 1400px; position: relative; z-index: 10;">
        <v-row align="center">
          <v-col cols="12" lg="6" class="text-left py-16">
            <div class="section-label mb-4">ENGINEERING THE NEXT GENERATION</div>
            <h1 class="hero-title text-white mb-6">
              Product<br>
              <span class="glow-text text-gradient">Development</span>
            </h1>
            <p class="hero-subtext text-grey mb-10">
              End-to-end product engineering from ideation to launch and beyond. We design, build, and scale state-of-the-art software systems.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="x-large" class="btn-primary px-8" height="56" @click="$router.push('/services')">
                Explore Services <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon>
              </v-btn>
              <v-btn size="x-large" variant="outlined" class="btn-outlined-hero px-8" height="56" @click="$router.push('/contact')">
                Contact Us
              </v-btn>
            </div>
          </v-col>
          
          <v-col cols="12" lg="6" class="d-none d-lg-block position-relative" style="height: 620px;">
            <!-- Floating Mockups 3D Scene -->
            <div class="scene-3d">
              <!-- Background Accent Ring -->
              <div class="hologram-ring"></div>

              <!-- Offset Secondary Phone (Backdrop) -->
              <div class="phone-mockup phone-secondary">
                <div class="phone-status-bar">
                  <span>10:42 AM</span>
                  <v-icon icon="mdi-wifi" size="12" class="ml-2"></v-icon>
                </div>
                <div class="phone-content pa-4">
                  <div class="dummy-bar short mb-4"></div>
                  <div class="dummy-circle mb-6"></div>
                  <div class="dummy-bar mb-3"></div>
                  <div class="dummy-bar mb-3"></div>
                  <div class="dummy-bar short"></div>
                </div>
              </div>

              <!-- Main Center Phone -->
              <div class="phone-mockup phone-primary">
                <!-- Status bar -->
                <div class="phone-status-bar d-flex justify-space-between px-6 py-2">
                  <span class="font-weight-bold" style="font-size:0.75rem;">02:38 AM</span>
                  <div class="d-flex align-center gap-1">
                    <v-icon icon="mdi-signal" size="12"></v-icon>
                    <v-icon icon="mdi-wifi" size="12"></v-icon>
                    <v-icon icon="mdi-battery" size="12"></v-icon>
                  </div>
                </div>

                <!-- App Header -->
                <div class="phone-app-header px-6 py-4 d-flex align-center">
                  <div class="avatar-gradient mr-3"></div>
                  <div>
                    <div class="dummy-text-line-1 mb-1"></div>
                    <div class="dummy-text-line-2"></div>
                  </div>
                  <v-icon icon="mdi-bell-outline" color="rgba(255,255,255,0.4)" size="18" class="ml-auto"></v-icon>
                </div>

                <!-- Analytics Chart -->
                <div class="phone-chart-wrap px-6 py-4">
                  <svg width="100%" height="110" viewBox="0 0 200 100">
                    <path d="M0,80 Q30,50 60,70 T120,30 T180,15 T200,30" fill="none" stroke="#00E5FF" stroke-width="4" style="filter: drop-shadow(0 0 8px rgba(0,229,255,0.5));" />
                    <path d="M0,80 Q30,50 60,70 T120,30 T180,15 T200,30 L200,100 L0,100 Z" fill="url(#phoneGrad)" opacity="0.15" />
                    <defs>
                      <linearGradient id="phoneGrad" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stop-color="#00E5FF" />
                        <stop offset="100%" stop-color="transparent" />
                      </linearGradient>
                    </defs>
                  </svg>
                </div>

                <!-- Feed Items -->
                <div class="px-6 py-2">
                  <div class="feed-item mb-3 d-flex align-center pa-3">
                    <div class="feed-dot blue mr-3"></div>
                    <div>
                      <div class="feed-title">Edge Node Node-04</div>
                      <div class="feed-desc text-caption">Database backup success</div>
                    </div>
                    <v-icon icon="mdi-check-circle" color="#00E5FF" size="14" class="ml-auto"></v-icon>
                  </div>
                  <div class="feed-item mb-3 d-flex align-center pa-3">
                    <div class="feed-dot purple mr-3"></div>
                    <div>
                      <div class="feed-title">Core Ingest Pipeline</div>
                      <div class="feed-desc text-caption">Processing 18 FPS video</div>
                    </div>
                    <v-icon icon="mdi-sync" color="#7C4DFF" size="14" class="ml-auto spin-slow"></v-icon>
                  </div>
                  <div class="feed-item d-flex align-center pa-3">
                    <div class="feed-dot green mr-3"></div>
                    <div>
                      <div class="feed-title">Security Alert Logs</div>
                      <div class="feed-desc text-caption">0 critical errors flagged</div>
                    </div>
                    <v-icon icon="mdi-shield-check" color="#00E676" size="14" class="ml-auto"></v-icon>
                  </div>
                </div>
              </div>
              
              <!-- Floating Hologram Card 1 (Top Right) -->
              <div class="hologram-card card-right-float pa-5 text-left">
                <div class="d-flex align-center mb-2">
                  <v-icon icon="mdi-chart-bell-curve-cumulative" color="#7C4DFF" size="24" class="mr-2"></v-icon>
                  <span class="text-caption text-uppercase text-grey font-weight-bold" style="letter-spacing:0.05em;">Efficiency</span>
                </div>
                <div class="text-h4 font-weight-black text-white mb-1">98.9%</div>
                <div class="text-caption text-grey">System throughput synced</div>
              </div>

              <!-- Floating Hologram Card 2 (Bottom Left) -->
              <div class="hologram-card card-left-float pa-5 text-left">
                <div class="d-flex align-center mb-2">
                  <v-icon icon="mdi-server-network" color="#00E5FF" size="24" class="mr-2"></v-icon>
                  <span class="text-caption text-uppercase text-grey font-weight-bold" style="letter-spacing:0.05em;">API Latency</span>
                </div>
                <div class="text-h4 font-weight-black text-white mb-1">14ms</div>
                <div class="text-caption text-grey">All edge systems responding</div>
              </div>
              
              <!-- Floating Code Snippet Card (Bottom Center) -->
              <div class="code-snippet-card pa-4 text-left font-family-monospace">
                <div class="d-flex gap-1-5 mb-2">
                  <span class="dot red"></span>
                  <span class="dot yellow"></span>
                  <span class="dot green"></span>
                </div>
                <div class="code-line"><span class="token-keyword">const</span> core = <span class="token-class">new</span> System()</div>
                <div class="code-line indent"><span class="token-comment">await</span> core.initialize()</div>
                <div class="code-line indent">core.deploy()</div>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- CORE SERVICES OVERVIEW -->
    <section class="py-24" style="background: #0A0D22;">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <div class="section-label justify-center mb-3">OUR EXPERTISE</div>
          <h2 class="text-h3 font-weight-bold text-white mb-4">Core Capabilities</h2>
          <p class="text-grey text-h6 font-weight-light max-w-600 mx-auto">We engineer high-performance systems designed for scale and security.</p>
        </div>
        
        <v-row class="g-6">
          <v-col v-for="s in coreServices" :key="s.title" cols="12" sm="6" lg="3" class="mb-4">
            <div class="glass-card pa-6 h-100 core-service-card text-center d-flex flex-column align-center">
              <div class="srv-icon mb-4 d-flex align-center justify-center" :style="{ background: s.color + '15', border: '1px solid ' + s.color + '30', borderRadius: '50%', width: '70px', height: '70px' }">
                <v-icon :icon="s.icon" :color="s.color" size="36"></v-icon>
              </div>
              <h3 class="text-h6 text-white font-weight-bold mb-3">{{ s.title }}</h3>
              <p class="text-grey text-body-2 mb-0" style="line-height:1.6;">{{ s.desc }}</p>
            </div>
          </v-col>
        </v-row>
        
        <div class="text-center mt-12">
          <v-btn color="#00E5FF" variant="text" size="large" class="font-weight-bold" @click="$router.push('/services')">
            Explore All Services <v-icon icon="mdi-arrow-right" class="ml-1"></v-icon>
          </v-btn>
        </div>
      </v-container>
    </section>

    <!-- ABOUT SECTION -->
    <section class="py-24" style="background: #0B0F19; border-top: 1px solid rgba(255,255,255,0.05); border-bottom: 1px solid rgba(255,255,255,0.05);">
      <v-container style="max-width:1200px">
        <v-row align="center">
          <v-col cols="12" md="6">
            <div class="section-label mb-3">WHO WE ARE</div>
            <h2 class="text-h3 font-weight-bold text-white mb-6 leading-tight">
              About Mirrorwebs<br>
              <span class="text-gradient font-weight-black" style="background: linear-gradient(90deg, #00E5FF, #7C4DFF); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Architecting the Digital Future</span>
            </h2>
            <p class="text-grey mb-6 text-subtitle-1 font-weight-light" style="line-height: 1.8;">
              At Mirrorwebs, we are not just a technology company; we are architects of digital transformation. Born from a passion for innovation, we have evolved into a powerhouse of creativity and engineering excellence, dedicated to solving the most complex business challenges.
            </p>
            <p class="text-grey mb-8" style="line-height: 1.8;">
              We pride ourselves on a culture of continuous learning and agility. Our team of seasoned developers, visionary designers, and strategic consultants work in perfect synergy to turn your boldest ideas into reality.
            </p>
            <div class="d-flex gap-8 mb-8">
              <div>
                <div class="text-h4 font-weight-black mb-1 text-gradient" style="background: linear-gradient(135deg, #00E5FF, #00B0FF); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">50+</div>
                <div class="text-caption text-grey text-uppercase font-weight-bold">Deployments Delivered</div>
              </div>
              <div>
                <div class="text-h4 font-weight-black mb-1 text-gradient" style="background: linear-gradient(135deg, #7C4DFF, #FF1744); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">40+</div>
                <div class="text-caption text-grey text-uppercase font-weight-bold">Engineering Experts</div>
              </div>
            </div>
            <v-btn color="primary" variant="outlined" size="large" class="btn-outlined-custom" @click="$router.push('/discover')">
              Discover Our Story <v-icon icon="mdi-chevron-right" class="ml-1"></v-icon>
            </v-btn>
          </v-col>
          
          <v-col cols="12" md="6" class="mt-8 mt-md-0">
            <div class="d-flex flex-column gap-6">
              <div class="glass-card decorative-about-card pa-8 d-flex align-center">
                <div class="icon-wrap mr-5 bg-blue-trans">
                  <v-icon icon="mdi-account-group-outline" color="#00E5FF" size="32"></v-icon>
                </div>
                <div>
                  <h3 class="text-h5 text-white font-weight-bold mb-1">Our Team Collaborating</h3>
                  <p class="text-grey mb-0 text-caption">Synchronized engineering squads operating under agile practices.</p>
                </div>
              </div>
              <div class="glass-card decorative-about-card pa-8 d-flex align-center">
                <div class="icon-wrap mr-5 bg-purple-trans">
                  <v-icon icon="mdi-office-building-cog-outline" color="#7C4DFF" size="32"></v-icon>
                </div>
                <div>
                  <h3 class="text-h5 text-white font-weight-bold mb-1">Modern Office Stack</h3>
                  <p class="text-grey mb-0 text-caption">Equipped with local server testbeds and high-end IoT nodes.</p>
                </div>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- FEATURED PROJECTS -->
    <section class="py-24 position-relative" style="background: #07091A;">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <div class="section-label justify-center mb-3">GLOBAL IMPACT</div>
          <h2 class="text-h3 font-weight-bold text-white mb-4">Featured Projects</h2>
          <p class="text-grey text-h6 font-weight-light max-w-600 mx-auto">Explore some of our successful projects that have transformed businesses.</p>
        </div>
        
        <v-row class="g-6">
          <v-col v-for="(p, i) in projects" :key="i" cols="12" md="6" lg="4" class="mb-6">
            <v-card class="glass-card project-card-home h-100 d-flex flex-column justify-space-between" color="transparent" elevation="0">
              <div class="card-gradient-indicator"></div>
              
              <!-- Project Image -->
              <div class="project-image-wrapper">
                <v-img :src="p.image" height="220" cover class="project-img"></v-img>
                <div class="image-overlay"></div>
              </div>

              <v-card-text class="pa-8 pb-4 flex-grow-1">
                <div class="text-overline text-uppercase font-weight-bold mb-2 color-accent">{{ p.category }}</div>
                <h3 class="text-h5 text-white mb-4 font-weight-bold">{{ p.title }}</h3>
                <p class="text-grey mb-0" style="line-height:1.6; font-size:0.92rem;">{{ p.desc }}</p>
              </v-card-text>
              <v-card-actions class="px-8 pb-8 pt-0">
                <v-btn variant="text" color="#00E5FF" class="px-0 font-weight-bold" style="text-transform:none;" @click="openProjectDetails(p)">
                  Read Case Study <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>
          </v-col>
        </v-row>
        
        <div class="text-center mt-12">
          <v-btn color="primary" variant="outlined" size="large" class="btn-outlined-custom" @click="$router.push('/portfolio')">
            View All Projects <v-icon icon="mdi-arrow-right" class="ml-1"></v-icon>
          </v-btn>
        </div>
      </v-container>
    </section>

    <!-- TESTIMONIALS -->
    <section class="py-24 position-relative" style="background: #0B0F19; border-top: 1px solid rgba(255,255,255,0.05);">
      <v-container style="max-width:1200px">
        <v-row align="center">
          <v-col cols="12" md="4">
            <div class="section-label mb-3">CLIENT SUCCESS</div>
            <h2 class="text-h3 font-weight-bold text-white mb-6 leading-tight">
              Trusted by<br>Industry Leaders
            </h2>
            <p class="text-grey mb-8" style="line-height: 1.8;">
              Our commitment to engineering excellence has earned the trust of visionary companies worldwide. See what our partners have to say about our delivery.
            </p>
            <div class="d-flex align-center gap-2 mb-8">
              <v-icon icon="mdi-star" color="#FFD600" size="24" v-for="i in 5" :key="i"></v-icon>
            </div>
            <div class="text-h5 text-white font-weight-bold">4.9/5</div>
            <div class="text-caption text-grey text-uppercase font-weight-bold">Average Client Rating</div>
          </v-col>
          
          <v-col cols="12" md="8">
            <v-row class="g-6">
              <v-col v-for="(t, i) in testimonials" :key="i" cols="12" sm="6">
                <div class="glass-card pa-8 h-100 testimonial-card position-relative overflow-hidden">
                  <v-icon icon="mdi-format-quote-open" color="rgba(255,255,255,0.03)" size="120" class="position-absolute" style="top:-20px; right:-20px; z-index:0;"></v-icon>
                  <div class="position-relative z-10 d-flex flex-column h-100 justify-space-between">
                    <p class="text-white text-body-1 font-italic mb-8" style="line-height: 1.7;">"{{ t.quote }}"</p>
                    <div class="d-flex align-center">
                      <v-avatar size="56" class="mr-4" style="border: 2px solid rgba(0,229,255,0.5);">
                        <v-img :src="t.image" cover></v-img>
                      </v-avatar>
                      <div>
                        <div class="text-subtitle-1 text-white font-weight-bold" style="line-height: 1.2;">{{ t.name }}</div>
                        <div class="text-caption text-grey">{{ t.role }}</div>
                      </div>
                    </div>
                  </div>
                </div>
              </v-col>
            </v-row>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- CALL TO ACTION -->
    <section class="py-24 text-center position-relative overflow-hidden" style="background: linear-gradient(180deg, #07091A 0%, #0A1128 100%);">
      <div class="orb orb-center"></div>
      <v-container style="max-width:800px; position:relative; z-index:5;">
        <h2 class="text-h2 font-weight-bold text-white mb-6 leading-tight">Ready to Transform Your Business?</h2>
        <p class="text-h6 text-grey font-weight-light mb-10" style="line-height:1.7;">
          Let's discuss how Mirrorwebs can help you achieve your digital goals with our expert solutions.
        </p>
        <v-btn size="x-large" class="btn-primary px-10" height="56" @click="$router.push('/contact')">
          Get in Touch <v-icon icon="mdi-send" class="ml-2"></v-icon>
        </v-btn>
      </v-container>
    </section>

    <!-- PROJECT DETAIL MODAL DIALOG -->
    <v-dialog v-model="dialogOpen" max-width="950" transition="dialog-bottom-transition" class="project-details-dialog">
      <div v-if="activeProject" class="glass-card project-modal pa-8 position-relative overflow-hidden">
        <!-- Colored Indicator Border at Top -->
        <div class="card-gradient-indicator" :style="{ background: 'linear-gradient(90deg, ' + (activeProject.color || '#00E5FF') + ', #7C4DFF)' }"></div>

        <!-- Close Button -->
        <v-btn icon="mdi-close" variant="text" color="white" class="close-btn" @click="dialogOpen = false"></v-btn>

        <!-- Category & Title -->
        <div class="mb-6">
          <span class="text-overline text-uppercase font-weight-bold" :style="{ color: activeProject.color || '#00E5FF' }">
            {{ activeProject.category }}
          </span>
          <h2 class="text-h4 text-white font-weight-bold mt-1 mb-2">{{ activeProject.title }}</h2>
          <div v-if="activeProject.client" class="text-caption font-weight-bold text-grey">
            CLIENT PARTNER: <span class="text-white">{{ activeProject.client }}</span>
          </div>
        </div>

        <v-row>
          <v-col cols="12" md="6" style="max-height: 600px; overflow-y: auto; padding-right: 16px;" class="custom-scrollbar">
            <h4 class="text-subtitle-1 text-white font-weight-bold mb-3">Project Overview</h4>
            <p class="text-grey mb-6" style="line-height: 1.7; font-size: 0.95rem; white-space: pre-wrap;">{{ activeProject.longDesc || activeProject.desc }}</p>

            <template v-if="activeProject.featureSections">
              <h4 class="text-subtitle-1 text-white font-weight-bold mb-3">✨ Key Features</h4>
              <div v-for="(section, idx) in activeProject.featureSections" :key="idx" class="mb-4">
                <h5 class="text-white font-weight-bold mb-2" :style="{ color: activeProject.color || '#00E5FF' }" style="font-size: 0.95rem;">{{ section.title }}</h5>
                <ul class="highlights-list">
                  <li v-for="point in section.points" :key="point" class="text-grey mb-2 d-flex align-start">
                    <v-icon icon="mdi-check-circle-outline" :color="activeProject.color || '#00E5FF'" size="18" class="mr-2 mt-1"></v-icon>
                    <span style="font-size: 0.9rem;" v-html="point.replace(/^([^:]+:)/, '<strong>$1</strong>')"></span>
                  </li>
                </ul>
              </div>
            </template>
            <template v-else>
              <h4 class="text-subtitle-1 text-white font-weight-bold mb-3">Key Highlights & Architecture</h4>
              <ul class="highlights-list mb-6">
                <li v-for="highlight in activeProject.highlights" :key="highlight" class="text-grey mb-2 d-flex align-start">
                  <v-icon icon="mdi-check-circle-outline" :color="activeProject.color || '#00E5FF'" size="18" class="mr-2 mt-1"></v-icon>
                  <span>{{ highlight }}</span>
                </li>
              </ul>
            </template>

            <template v-if="activeProject.techStack">
              <h4 class="text-subtitle-1 text-white font-weight-bold mb-3 mt-6">🛠️ Technology Stack</h4>
              <ul class="highlights-list mb-6">
                <li v-for="tech in activeProject.techStack" :key="tech" class="text-grey mb-2 d-flex align-start">
                  <v-icon icon="mdi-code-tags" :color="activeProject.color || '#00E5FF'" size="18" class="mr-2 mt-1"></v-icon>
                  <span style="font-size: 0.9rem;" v-html="tech.replace(/^([^:]+:)/, '<strong>$1</strong>')"></span>
                </li>
              </ul>
            </template>

            <template v-if="activeProject.businessValue">
              <h4 class="text-subtitle-1 text-white font-weight-bold mb-3">📈 Business Value</h4>
              <p class="text-grey mb-6" style="line-height: 1.7; font-size: 0.95rem;">
                {{ activeProject.businessValue }}
              </p>
            </template>
          </v-col>

          <v-col cols="12" md="6" style="max-height: 600px; overflow-y: auto;" class="custom-scrollbar">
            <h4 class="text-subtitle-1 text-white font-weight-bold mb-3">Image Proofs</h4>
            <div class="image-gallery-container mb-6">
              <v-row class="g-2">
                <v-col cols="12" v-for="(img, idx) in activeProject.images" :key="idx">
                  <div class="gallery-image-wrap rounded-lg overflow-hidden position-relative border-glass">
                    <v-img :src="img.src" cover height="180" class="gallery-img"></v-img>
                    <div class="image-overlay pa-2 d-flex align-end">
                      <span class="text-caption text-white font-weight-bold">{{ img.caption }}</span>
                    </div>
                  </div>
                </v-col>
              </v-row>
            </div>

            <h4 class="text-subtitle-1 text-white font-weight-bold mb-3">Video Proofs</h4>
            <div class="video-proof-container rounded-lg overflow-hidden position-relative border-glass">
              <video 
                v-if="activeProject.videoUrl" 
                controls 
                style="width: 100%; height: auto; display: block;" 
                :poster="activeProject.image"
              >
                <source :src="activeProject.videoUrl" type="video/mp4">
                Your browser does not support the video tag.
              </video>
              <div class="image-overlay pa-2 d-flex align-end pointer-events-none" style="pointer-events: none;">
                <span class="text-caption text-white font-weight-bold">{{ activeProject.videoCaption || 'Demonstration Video' }}</span>
              </div>
            </div>
          </v-col>
        </v-row>

        <!-- Footer Action -->
        <div class="d-flex justify-end mt-8 pt-4" style="border-top: 1px solid rgba(255, 255, 255, 0.08);">
          <v-btn color="grey" variant="text" class="mr-4" @click="dialogOpen = false">Close</v-btn>
          <v-btn :style="{ background: activeProject.color || '#00E5FF', color: '#07091a' }" class="font-weight-bold px-6" @click="$router.push('/contact')">
            Inquire About Similar Architecture
          </v-btn>
        </div>
      </div>
    </v-dialog>

  </div>
</template>

<script setup>
import { ref } from 'vue'
import fleetErpImg from '../assets/projects/fleet_erp.png'
import enterpriseHrmsImg from '../assets/projects/enterprise_hrms.png'
import autoFuelImg from '../assets/projects/auto_fuel.png'
import anprSystemImg from '../assets/projects/anpr_system.png'
import constructionErpImg from '../assets/projects/construction_erp.png'
import legalSysImg from '../assets/projects/legal_sys.png'

import client1Img from '../assets/testimonials/client_1.png'
import client2Img from '../assets/testimonials/client_2.png'

const coreServices = [
  { title: "Custom Software", icon: "mdi-code-braces", desc: "End-to-end enterprise software tailored to your specific operational workflows.", color: "#00E5FF" },
  { title: "AI & Machine Learning", icon: "mdi-brain", desc: "Integrating cognitive technologies to automate and optimize business processes.", color: "#7C4DFF" },
  { title: "Cloud Infrastructure", icon: "mdi-cloud-outline", desc: "Scalable, secure, and highly available cloud deployments across AWS, GCP, and Azure.", color: "#00E676" },
  { title: "IoT Solutions", icon: "mdi-router-wireless", desc: "Connecting devices and edge networks to deliver real-time data insights.", color: "#FF9100" }
]

const testimonials = [
  { quote: "Mirrorwebs transformed our entire legacy system into a scalable edge-AI platform. Their engineering depth is unmatched.", name: "Sarah Jenkins", role: "CTO, Nexus Dynamics", image: client1Img },
  { quote: "The speed and quality of delivery are phenomenal. They don't just build software; they engineer future-proof solutions.", name: "Marcus Chen", role: "VP Engineering, GlobalCorp", image: client2Img }
]

const dialogOpen = ref(false)
const activeProject = ref(null)

const openProjectDetails = (project) => {
  activeProject.value = project
  dialogOpen.value = true
}

const projects = [
  { 
    title: 'Fleet Management ERP', category: 'Government', color: '#00E5FF', 
    desc: 'Comprehensive fleet management system for tracking, maintenance, and dispatch of police vehicles.', 
    image: fleetErpImg,
    longDesc: 'Our custom-engineered Fleet Management system delivers real-time asset tracking, predictive vehicle health maintenance, automated dispatch workflows, and dynamic log records tailored for large-scale police fleets. Built with resilient microservices architecture, it integrates directly with telemetry units to monitor vehicle usage parameters.',
    highlights: [
      'Real-time GPS tracking and live operational route visualization.',
      'Predictive engine warning diagnosis and service reminders.',
      'Seamless deployment matching state-wide police compliance guidelines.',
      'High-throughput system supporting thousands of active vehicles.'
    ],
    images: [{ src: fleetErpImg, caption: 'Live Map Tracking Dashboard' }],
    videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4',
    videoCaption: 'Live Demo Proof (Simulated)'
  },
  { 
    title: 'Enterprise HRMS', category: 'Enterprise', color: '#7C4DFF',
    desc: 'A comprehensive Human Resource Management System designed for modern organizations to manage the entire employee lifecycle.', 
    image: enterpriseHrmsImg,
    longDesc: 'A powerful cloud-native Human Resource Management System. It coordinates onboarding, time-tracking, performance assessments, and custom benefits databases into a clean dashboard console.',
    highlights: [
      'Automated onboarding workflows with interactive document upload.',
      'Dynamic payroll calculation with built-in regional tax rules.',
      'Interactive team organization charts and skill tracking registries.'
    ],
    images: [{ src: enterpriseHrmsImg, caption: 'Employee Profile Dashboard Layout' }],
    videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4',
    videoCaption: 'Onboarding Workflow Video Proof'
  },
  { 
    title: 'Auto Fuel Dispensing', category: 'IoT Solutions', color: '#00E676',
    desc: 'Automated fuel dispensing system integrated with fleet cards for transparent fuel management.', 
    image: autoFuelImg,
    longDesc: 'An advanced IoT solution designed to automate fuel dispensing loops. Operating on secure RFID/NFC chips embedded inside official vehicles, this system completely eradicates manual billing errors and optimizes fuel accountability logs for government accounts.',
    highlights: [
      'NFC/RFID hardware card authentication protocol integration.',
      'Instantaneous ledger synchronization with central police accounts.',
      'Tamper-proof smart hardware telemetry interfaces.',
      'Real-time alerts for irregular refuel logs or capacity deviations.'
    ],
    images: [{ src: autoFuelImg, caption: 'Refueling Logs Terminal Screen' }],
    videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4',
    videoCaption: 'Hardware Integration Video Proof'
  },
  { 
    title: 'Intelligent AI Surveillance & ANPR System', category: 'AI & Computer Vision / Enterprise Surveillance', color: '#FF9100',
    client: 'Fuel Station Automation, Smart City, Toll Management',
    desc: 'Automatic Number Plate Recognition system for vehicle access control in gated communities and corporate offices.', 
    image: anprSystemImg,
    longDesc: 'A production-grade, multi-camera AI Surveillance and Automatic Number Plate Recognition (ANPR) system designed for high-traffic environments. Built to operate 24/7, the system ingests live RTSP camera feeds, performs real-time edge AI inference, and delivers actionable, highly accurate vehicle telemetry through a low-latency WebRTC dashboard.\n\nThis platform transforms standard IP cameras into intelligent IoT sensors capable of orchestrating facility operations, monitoring vehicle flow, and automating event logging without human intervention.',
    featureSections: [
      {
        title: '1. High-Fidelity License Plate Recognition (ANPR)',
        points: [
          'Intelligent OCR Engine: Built with a custom error-correction algorithm tailored specifically for strict RTO license plate formats.',
          'Smart Optical Correction: Automatically resolves common visual confusions (e.g., misreading \'5\' as \'S\' or \'8\' as \'B\') using deterministic regional logic.',
          'Format Validation: Employs dynamic 6-character and 10-character strict validation to ensure only 100% accurate plates are logged into the database, rejecting partial scans or background text.'
        ]
      },
      {
        title: '2. Advanced Vehicle Tracking & Classification',
        points: [
          'Temporal Anti-Confusion Logic: Uses time-series voting to ensure stable vehicle classification (Car, Truck, Bus, Motorcycle, Scooter) across frames, preventing visual flickering.',
          'Plate-Driven Smart Classification: Integrates domain knowledge to automatically correct YOLO visual misclassifications.',
          'Smooth Trajectory Interpolation: Employs real-time kinematic bounding box interpolation to eliminate camera jitter and provide buttery-smooth tracking.'
        ]
      },
      {
        title: '3. Spatial Intelligence & Object Geofencing',
        points: [
          'Dynamic ROI Zoning: Administrators can map virtual Regions of Interest (ROI) to specific operational bays.',
          'Operational Component Association: The system spatially links operational tools—such as active fueling nozzles—directly to the vehicle occupying the zone.',
          'Algorithmic False-Positive Suppression: Uses advanced spatial distance calculations to differentiate between an actively moving nozzle and a static idle hose, completely filtering out background noise.'
        ]
      },
      {
        title: '4. Sub-Second Real-Time Dashboard',
        points: [
          'WebRTC Live Streaming: Delivers ultra-low latency live video feeds directly to the web browser, complete with AI overlays.',
          'Focused UI/UX: The dashboard intelligently filters complex telemetry to show operators exactly what matters.',
          'WebSocket Event Bridge: Instantly pushes database events, plate captures, and operational alerts to the frontend in real-time.'
        ]
      }
    ],
    techStack: [
      'AI & Computer Vision: YOLOv8 (Custom Trained Models), ByteTrack (Multi-Object Tracking), PaddleOCR',
      'Backend Architecture: Python, FastAPI, OpenCV, Multiprocessing pipelines',
      'Video Streaming: WebRTC (aiortc), RTSP stream orchestration, FFmpeg',
      'Database & ORM: MongoDB, SQLite, SQLAlchemy, Alembic (Migrations)',
      'Frontend Dashboard: Vue.js 3 (Composition API), Vite, WebSockets, HTML5/CSS3 (Glassmorphism UI)'
    ],
    businessValue: 'This system drastically reduces manual oversight by automating the logging of vehicle entries and operational events. By coupling highly accurate ANPR with spatial tracking, businesses can track exactly which vehicle utilized which bay, combat operational shrinkage, and build rich analytics on vehicle flow and peak operational times.',
    images: [{ src: anprSystemImg, caption: 'AI Cam Interface Feed Logs' }],
    videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4',
    videoCaption: 'Real-time Camera Parsing Proof'
  },
  { 
    title: 'Construction ERP', category: 'Government', color: '#FF1744',
    desc: 'End-to-end construction management ERP for monitoring housing projects, inventory, and finances.', 
    image: constructionErpImg,
    longDesc: 'A full-scale custom Enterprise Resource Planning platform configured to track housing project lifecycles. From raw material stock tracking, vendor procurement logs, bill clearing cycles, to project milestone inspections—everything is organized in a single secure system.',
    highlights: [
      'Automated milestone approval work-flows for site engineers.',
      'Multi-warehouse material stock tracking with warning triggers.',
      'Secure ledger audit capability for public accounting verification.',
      'Centralized admin dashboard showcasing completion percentages.'
    ],
    images: [{ src: constructionErpImg, caption: 'Project Milestones & Timeline Gantt Chart' }],
    videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4',
    videoCaption: 'Platform Navigation Video Proof'
  },
  { 
    title: 'Legal Management System', category: 'Enterprise', color: '#00B0FF',
    desc: 'Digital platform for managing legal cases, documentation, and court proceedings.', 
    image: legalSysImg,
    longDesc: 'A specialized case management workspace configured for legal departments. It automates case progression tracking, securely archives legal documentation with fine-grained access controls, and logs court hearing histories with intelligent scheduling notifications.',
    highlights: [
      'Document security architecture with role-based access permissions.',
      'Automated notification loops alerting lawyers about upcoming case dates.',
      'Comprehensive history log for past cases and decisions.',
      'Integrated text-searchable archive index for quick search queries.'
    ],
    images: [{ src: legalSysImg, caption: 'Case Index Grid & Document Archive' }],
    videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4',
    videoCaption: 'Document Rendering Engine Video Proof'
  }
]
</script>

<style scoped>
.home-page {
  background: #07091a;
  min-height: 100vh;
}
.hero-viewport {
  min-height: 95vh; 
  position: relative; 
  overflow: hidden; 
  background: #07091A; 
  display: flex; 
  align-items: center;
}
.hero-radial-overlay {
  position:absolute; 
  top:0; 
  left:0; 
  right:0; 
  bottom:0; 
  background: radial-gradient(circle at 50% 50%, rgba(0,229,255,0.04) 0%, rgba(7,9,26,1) 75%);
}
.hero-grid-perspective {
  position:absolute; 
  top:0; 
  left:0; 
  width:100%; 
  height:100%; 
  background-image: linear-gradient(rgba(0, 229, 255, 0.02) 1px, transparent 1px), linear-gradient(90deg, rgba(0, 229, 255, 0.02) 1px, transparent 1px); 
  background-size: 60px 60px; 
  perspective: 800px; 
  transform-origin: 50% 100%; 
  transform: rotateX(55deg) scale(2); 
  opacity: 0.25;
}
.hero-title {
  font-size: clamp(3rem, 6vw, 5rem); 
  font-weight: 900; 
  line-height: 1.05; 
  letter-spacing: -0.02em;
}
.hero-subtext {
  font-size: 1.25rem; 
  max-width: 540px; 
  line-height: 1.7; 
  font-weight: 300;
}

/* Orbs */
.orb {
  border-radius: 50%; 
  position: absolute;
  filter: blur(120px);
}
.orb-blue {
  width: 600px;
  height: 600px;
  top: -150px;
  right: -50px;
  opacity: 0.15; 
  background: #00E5FF; 
}
.orb-purple {
  width: 700px;
  height: 700px;
  bottom: -250px;
  left: -150px;
  opacity: 0.12; 
  background: #7C4DFF; 
}
.orb-center {
  width: 500px;
  height: 500px;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  background: radial-gradient(circle, rgba(0, 229, 255, 0.05) 0%, rgba(124, 77, 255, 0.03) 60%, transparent 100%);
  filter: blur(60px);
}

/* Buttons */
.btn-outlined-hero {
  border-color: rgba(255,255,255,0.15) !important;
  color: white !important; 
  border-radius: 10px; 
  text-transform: none; 
  backdrop-filter: blur(10px);
  transition: all 0.3s ease;
}
.btn-outlined-hero:hover {
  background: rgba(255,255,255,0.03);
  border-color: rgba(255,255,255,0.3) !important;
}
.btn-outlined-custom {
  border-color: rgba(255, 255, 255, 0.15) !important;
  color: #fff !important;
  border-radius: 10px;
  text-transform: none;
}
.btn-outlined-custom:hover {
  border-color: #00E5FF !important;
  background: rgba(0, 229, 255, 0.02);
}

/* 3D Scene styling */
.scene-3d {
  position: absolute; 
  width: 100%; 
  height: 100%; 
  perspective: 1200px; 
  transform-style: preserve-3d;
}
.hologram-ring {
  position: absolute;
  top: 15%;
  left: 15%;
  width: 450px;
  height: 450px;
  border: 1px dashed rgba(0, 229, 255, 0.15);
  border-radius: 50%;
  transform: rotateX(70deg) rotateY(10deg);
  animation: spinRing 40s linear infinite;
}
@keyframes spinRing {
  0% { transform: rotateX(70deg) rotateY(10deg) rotateZ(0deg); }
  100% { transform: rotateX(70deg) rotateY(10deg) rotateZ(360deg); }
}

.phone-mockup {
  position: absolute; 
  border-radius: 32px; 
  box-shadow: 0 40px 80px rgba(0,0,0,0.8);
  overflow: hidden; 
  backdrop-filter: blur(15px);
  transform-style: preserve-3d;
}
.phone-primary {
  top: 6%; 
  left: 28%; 
  width: 290px; 
  height: 570px; 
  background: rgba(8, 12, 33, 0.85); 
  border: 2px solid rgba(0, 229, 255, 0.25); 
  box-shadow: 0 40px 80px rgba(0,0,0,0.8), 0 0 50px rgba(0,229,255,0.15); 
  transform: rotateY(-18deg) rotateX(12deg); 
  animation: floatPhonePrimary 6s ease-in-out infinite;
}
.phone-secondary {
  top: 15%; 
  left: 12%; 
  width: 260px; 
  height: 500px; 
  background: rgba(12, 8, 33, 0.65); 
  border: 1.5px solid rgba(124, 77, 255, 0.15); 
  opacity: 0.5;
  transform: rotateY(-18deg) rotateX(12deg) translateZ(-80px);
  animation: floatPhoneSecondary 6s ease-in-out infinite;
}
@keyframes floatPhonePrimary {
  0%, 100% { transform: rotateY(-18deg) rotateX(12deg) translateY(0); }
  50% { transform: rotateY(-18deg) rotateX(12deg) translateY(-12px); }
}
@keyframes floatPhoneSecondary {
  0%, 100% { transform: rotateY(-18deg) rotateX(12deg) translateZ(-80px) translateY(0); }
  50% { transform: rotateY(-18deg) rotateX(12deg) translateZ(-80px) translateY(-8px); }
}

.phone-status-bar {
  border-bottom: 1px solid rgba(255,255,255,0.05);
  color: rgba(255,255,255,0.6);
}
.phone-app-header {
  border-bottom: 1px solid rgba(255,255,255,0.05);
}
.avatar-gradient {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: linear-gradient(45deg, #7C4DFF, #00E5FF);
}
.dummy-text-line-1 {
  width: 90px;
  height: 9px;
  background: rgba(255,255,255,0.25);
  border-radius: 4.5px;
}
.dummy-text-line-2 {
  width: 50px;
  height: 7px;
  background: rgba(255,255,255,0.1);
  border-radius: 3.5px;
}
.phone-chart-wrap {
  border-bottom: 1px solid rgba(255,255,255,0.05);
}
.feed-item {
  background: rgba(255,255,255,0.02);
  border: 1px solid rgba(255,255,255,0.04);
  border-radius: 12px;
}
.feed-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}
.feed-dot.blue { background: #00E5FF; }
.feed-dot.purple { background: #7C4DFF; }
.feed-dot.green { background: #00E676; }
.feed-title {
  font-size: 0.8rem;
  font-weight: 700;
  color: white;
}
.feed-desc {
  color: rgba(255,255,255,0.4);
}
.spin-slow {
  animation: spin 3s linear infinite;
}
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

/* Secondary phone placeholders */
.phone-secondary .dummy-bar {
  height: 10px; background: rgba(255,255,255,0.1); border-radius: 5px; width: 100%;
}
.phone-secondary .dummy-bar.short {
  width: 60%;
}
.phone-secondary .dummy-circle {
  width: 50px; height: 50px; border-radius: 50%; background: rgba(255,255,255,0.05); margin: 0 auto;
}

/* Hologram Cards */
.hologram-card {
  position: absolute; 
  background: rgba(10, 15, 43, 0.7); 
  border: 1.5px solid rgba(124, 77, 255, 0.35); 
  border-radius: 20px; 
  backdrop-filter: blur(12px); 
  box-shadow: 0 20px 40px rgba(0,0,0,0.5), 0 0 20px rgba(124,77,255,0.1);
}
.card-right-float {
  top: 25%; 
  right: -2%; 
  width: 210px; 
  transform: translateZ(50px) rotateY(-22deg); 
  animation: floatCardRight 5s ease-in-out infinite;
}
.card-left-float {
  bottom: 22%;
  left: 2%;
  width: 200px;
  border-color: rgba(0, 229, 255, 0.35);
  box-shadow: 0 20px 40px rgba(0,0,0,0.5), 0 0 20px rgba(0,229,255,0.1);
  transform: translateZ(40px) rotateY(18deg);
  animation: floatCardLeft 5.5s ease-in-out infinite;
}
@keyframes floatCardRight {
  0%, 100% { transform: translateZ(50px) rotateY(-22deg) translateY(0); }
  50% { transform: translateZ(50px) rotateY(-22deg) translateY(-14px); }
}
@keyframes floatCardLeft {
  0%, 100% { transform: translateZ(40px) rotateY(18deg) translateY(0); }
  50% { transform: translateZ(40px) rotateY(18deg) translateY(12px); }
}

/* Code Snippet Card */
.code-snippet-card {
  position: absolute; 
  bottom: 8%; 
  left: 26%; 
  width: 230px; 
  background: rgba(3, 5, 15, 0.9); 
  border: 1px solid rgba(0, 229, 255, 0.2); 
  border-radius: 14px; 
  transform: translateZ(80px); 
  box-shadow: 0 30px 60px rgba(0,0,0,0.6);
  animation: floatCode 6.2s ease-in-out infinite;
}
@keyframes floatCode {
  0%, 100% { transform: translateZ(80px) translateY(0); }
  50% { transform: translateZ(80px) translateY(-10px); }
}
.code-snippet-card .dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  display: inline-block;
}
.code-snippet-card .dot.red { background: #FF1744; }
.code-snippet-card .dot.yellow { background: #FF9100; }
.code-snippet-card .dot.green { background: #00E676; }
.code-line {
  font-size: 0.72rem;
  line-height: 1.6;
}
.code-line.indent {
  padding-left: 12px;
}
.token-keyword { color: #7C4DFF; }
.token-class { color: #00E5FF; }
.token-comment { color: rgba(255,255,255,0.6); }

/* About Us Section Decorators */
.decorative-about-card {
  border: 1px solid rgba(255,255,255,0.04);
  transition: all 0.3s ease;
}
.decorative-about-card:hover {
  transform: translateY(-3px);
  border-color: rgba(255,255,255,0.1);
  background: rgba(255,255,255,0.02);
}
.icon-wrap {
  width: 60px;
  height: 60px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.bg-blue-trans { background: rgba(0, 229, 255, 0.08); }
.bg-purple-trans { background: rgba(124, 77, 255, 0.08); }

/* Project Cards */
.project-card-home {
  border: 1px solid rgba(255, 255, 255, 0.04) !important;
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
  position: relative;
  overflow: hidden;
  background: rgba(255,255,255,0.01) !important;
}
.project-card-home:hover {
  transform: translateY(-6px);
  border-color: rgba(0, 229, 255, 0.2) !important;
  box-shadow: 0 16px 35px rgba(0,0,0,0.5);
  background: rgba(255,255,255,0.02) !important;
}
.card-gradient-indicator {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  background: linear-gradient(90deg, #00E5FF, #7C4DFF);
  opacity: 0.15;
  transition: opacity 0.3s ease;
}
.project-card-home:hover .card-gradient-indicator {
  opacity: 1;
}
.color-accent {
  color: #00E5FF;
}

.project-image-wrapper {
  position: relative;
  overflow: hidden;
}
.project-img {
  transition: transform 0.5s ease;
}
.project-card-home:hover .project-img {
  transform: scale(1.05);
}
.image-overlay {
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: linear-gradient(to bottom, rgba(7, 9, 26, 0) 0%, rgba(7, 9, 26, 0.4) 60%, rgba(7, 9, 26, 0.9) 100%);
  pointer-events: none;
}

.core-service-card {
  border: 1px solid rgba(255,255,255,0.04);
  transition: all 0.3s ease;
  background: rgba(255,255,255,0.01);
}
.core-service-card:hover {
  transform: translateY(-5px);
  border-color: rgba(0, 229, 255, 0.2);
  background: rgba(255,255,255,0.03);
  box-shadow: 0 10px 30px rgba(0,0,0,0.5);
}

.testimonial-card {
  border: 1px solid rgba(255,255,255,0.05);
  background: linear-gradient(145deg, rgba(255,255,255,0.03) 0%, rgba(255,255,255,0.01) 100%);
  transition: all 0.3s ease;
}
.testimonial-card:hover {
  border-color: rgba(124, 77, 255, 0.3);
  transform: translateY(-4px);
  box-shadow: 0 15px 35px rgba(0,0,0,0.4);
}

.max-w-600 { max-width: 600px; }
.gap-1-5 { gap: 6px; }
.gap-4 { gap: 16px; }
.gap-6 { gap: 24px; }
.gap-8 { gap: 32px; }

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
.image-gallery-container {
  max-height: 250px;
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
.border-glass {
  border: 1px solid rgba(255, 255, 255, 0.08);
}
.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: rgba(255,255,255,0.02);
  border-radius: 4px;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: rgba(255,255,255,0.1);
  border-radius: 4px;
}
.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background: rgba(255,255,255,0.2);
}
</style>