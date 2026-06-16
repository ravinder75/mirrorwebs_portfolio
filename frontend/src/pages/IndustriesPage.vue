<template>
  <div class="industries-page pb-16">
    <!-- HERO SECTION -->
    <section class="page-hero hero-viewport">
      <div class="hero-bg-image" :style="{ backgroundImage: `url(${industriesBg})` }"></div>
      <div class="hero-radial-overlay"></div>
      <div class="hero-grid-perspective"></div>
      
      <!-- Glowing Orbs -->
      <div class="orb orb-blue"></div>
      <div class="orb orb-purple"></div>

      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center mb-3">MARKET SECTORS</div>
        <h1 class="hero-title text-white mb-6">
          Industries We <span class="glow-text text-gradient">Transform</span>
        </h1>
        <p class="hero-subtext text-grey mx-auto">
          Delivering specialized edge-AI, IoT, and enterprise software solutions tailored to the unique challenges of diverse sectors.
        </p>
      </v-container>
    </section>

    <!-- INDUSTRIES GRID -->
    <section class="py-16">
      <v-container style="max-width:1200px">
        <v-row class="g-6">
          <v-col v-for="i in industries" :key="i.name" cols="12" md="6" lg="4" class="mb-6">
            <div class="glass-card industry-card pa-0 h-100 d-flex flex-column position-relative overflow-hidden">
              <div class="card-gradient-indicator" :style="{ background: 'linear-gradient(90deg, ' + i.color + ', transparent)' }"></div>
              
              <div class="industry-image-wrapper">
                <v-img :src="i.image" height="200" cover class="industry-img"></v-img>
                <div class="image-overlay"></div>
              </div>

              <div class="pa-8 d-flex flex-column justify-space-between flex-grow-1">
                <div>
                  <div class="d-flex align-center mb-6">
                    <div class="ind-icon-wrap mr-4" style="background: transparent; border: none; padding: 0;">
                      <img :src="i.logo" :alt="i.name" style="width: 56px; height: 56px; object-fit: contain; border-radius: 8px;" />
                    </div>
                    <h3 class="text-h5 text-white font-weight-bold">{{ i.name }}</h3>
                  </div>
                  <p class="text-grey mb-6" style="line-height:1.6; font-size:0.95rem;">{{ i.desc }}</p>
                </div>
                <div>
                  <div class="d-flex flex-wrap gap-2 mb-6">
                    <v-chip v-for="tag in i.tags" :key="tag" class="custom-chip" size="small">{{ tag }}</v-chip>
                  </div>
                  <v-btn variant="text" color="#00E5FF" class="px-0 font-weight-bold" style="text-transform:none;" @click="$router.push('/contact')">
                    Discuss Your Project <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon>
                  </v-btn>
                </div>
              </div>
            </div>
          </v-col>
        </v-row>

        <!-- ALTERNATIVE CTA -->
        <div class="cta-panel text-center pa-12 mt-16 position-relative overflow-hidden">
          <div class="cta-glow"></div>
          <h2 class="text-h4 font-weight-bold text-white mb-4 position-relative z-10">Don't See Your Industry?</h2>
          <p class="text-subtitle-1 text-grey mb-8 max-w-600 mx-auto position-relative z-10">
            Our capabilities are highly adaptable. We engineer custom solutions tailored to any complex operational framework.
          </p>
          <v-btn size="large" class="btn-primary px-8 position-relative z-10" height="50" @click="$router.push('/contact')">
            Let's Talk Innovation <v-icon icon="mdi-lightbulb-on-outline" class="ml-2"></v-icon>
          </v-btn>
        </div>
      </v-container>
    </section>
  </div>
</template>

<script setup>
import industriesBg from '../assets/hero/industries.png'
import govImg from '../assets/industries/ind_gov.png'
import fintechImg from '../assets/industries/ind_fintech.png'
import healthImg from '../assets/industries/ind_health.png'
import retailImg from '../assets/industries/ind_retail.png'
import realestateImg from '../assets/industries/ind_realestate.png'
import logisticsImg from '../assets/industries/ind_logistics.png'
import legalImg from '../assets/industries/ind_legal.png'
import edtechImg from '../assets/industries/ind_edtech.png'
import mfgImg from '../assets/industries/ind_mfg.png'

import iconGov from '../assets/industries/icon_gov.png'
import iconFintech from '../assets/industries/icon_fintech.png'
import iconHealth from '../assets/industries/icon_health.png'
import iconRetail from '../assets/industries/icon_retail.png'
import iconRealestate from '../assets/industries/icon_realestate.png'
import iconLogistics from '../assets/industries/icon_logistics.png'
import iconLegal from '../assets/industries/icon_legal.png'
import iconEdtech from '../assets/industries/icon_edtech.png'
import iconMfg from '../assets/industries/icon_mfg.png'

const industries = [
  { name: 'Government & Public Sector', desc: 'Enhancing transparency and efficiency in governance with secure, scalable digital platforms for citizen services and administration.', tags: ['E-Governance Portals', 'Smart City Solutions', 'Public Safety Systems'], logo: iconGov, color: '#00E5FF', bg: 'rgba(0, 229, 255, 0.08)', image: govImg },
  { name: 'FinTech & Banking', desc: 'Powering the future of finance with secure core banking systems, payment gateways, and blockchain-enabled transaction layers.', tags: ['Core Banking Systems', 'Digital Wallets', 'Fraud Detection AI'], logo: iconFintech, color: '#7C4DFF', bg: 'rgba(124, 77, 255, 0.08)', image: fintechImg },
  { name: 'Healthcare & Life Sciences', desc: 'Revolutionizing patient care through telemedicine, electronic health records, and AI-driven diagnostic assistance tools.', tags: ['Telemedicine Apps', 'EHR/EMR Systems', 'Health Analytics'], logo: iconHealth, color: '#FF1744', bg: 'rgba(255, 23, 68, 0.08)', image: healthImg },
  { name: 'Retail & E-Commerce', desc: 'Creating seamless omnichannel shopping experiences with robust e-commerce engines and smart inventory management.', tags: ['Omnichannel Platforms', 'Inventory Management', 'Customer Loyalty Apps'], logo: iconRetail, color: '#00E676', bg: 'rgba(0, 230, 118, 0.08)', image: retailImg },
  { name: 'Real Estate & Construction', desc: 'Digitizing the built world with construction ERPs, smart building management, and virtual property tour platforms.', tags: ['Construction ERP', 'Smart Home IoT', 'Property Management'], logo: iconRealestate, color: '#FF9100', bg: 'rgba(255, 145, 0, 0.08)', image: realestateImg },
  { name: 'Logistics & Supply Chain', desc: 'Optimizing fleet operations and supply chains with real-time tracking, route optimization, and automated warehouse management.', tags: ['Fleet Management', 'Supply Chain Analytics', 'Last-Mile Delivery'], logo: iconLogistics, color: '#00E5FF', bg: 'rgba(0, 229, 255, 0.08)', image: logisticsImg },
  { name: 'Legal & Corporate', desc: 'Streamlining legal workflows and corporate governance with document automation, case management, and compliance tools.', tags: ['Legal Case Management', 'Contract Automation', 'Corporate Compliance'], logo: iconLegal, color: '#7C4DFF', bg: 'rgba(124, 77, 255, 0.08)', image: legalImg },
  { name: 'Education & EdTech', desc: 'Transforming learning with interactive LMS platforms, virtual classrooms, and personalized student engagement systems.', tags: ['Learning Management', 'Virtual Classrooms', 'Student Analytics'], logo: iconEdtech, color: '#FF1744', bg: 'rgba(255, 23, 68, 0.08)', image: edtechImg },
  { name: 'Manufacturing & Industry 4.0', desc: 'Driving operational excellence with IoT sensors, predictive maintenance, and smart factory automation solutions.', tags: ['Industrial IoT', 'Predictive Maintenance', 'Smart Factory'], logo: iconMfg, color: '#00E676', bg: 'rgba(0, 230, 118, 0.08)', image: mfgImg }
]
</script>

<style scoped>
.industries-page {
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

/* Industry Cards */
.ind-icon-wrap {
  width: 56px;
  height: 56px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.industry-card {
  border: 1px solid rgba(255,255,255,0.04);
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
  background: rgba(255,255,255,0.01);
  cursor: pointer;
}
.industry-card:hover {
  border-color: rgba(255, 255, 255, 0.1);
  transform: translateY(-5px);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4);
  background: rgba(255,255,255,0.02);
}
.card-gradient-indicator {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  opacity: 0.15;
  transition: opacity 0.3s ease;
}
.industry-card:hover .card-gradient-indicator {
  opacity: 1;
}

.industry-image-wrapper {
  position: relative;
  overflow: hidden;
}
.industry-img {
  transition: transform 0.5s ease;
}
.industry-card:hover .industry-img {
  transform: scale(1.05);
}
.image-overlay {
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: linear-gradient(to bottom, rgba(7, 9, 26, 0) 0%, rgba(7, 9, 26, 0.4) 60%, rgba(7, 9, 26, 0.9) 100%);
  pointer-events: none;
}

.custom-chip {
  background: rgba(255,255,255,0.02) !important;
  border: 1px solid rgba(255,255,255,0.08) !important;
  color: rgba(255,255,255,0.7) !important;
  font-size: 0.75rem !important;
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
.gap-2 { gap: 8px; }
</style>