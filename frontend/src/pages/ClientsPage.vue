<template>
  <div class="clients-page pb-16">
    <!-- HERO SECTION -->
    <section class="page-hero hero-viewport">
      <div class="hero-bg-image" :style="{ backgroundImage: `url(${clientsBg})` }"></div>
      <div class="hero-radial-overlay"></div>
      <div class="hero-grid-perspective"></div>
      
      <!-- Glowing Orbs -->
      <div class="orb orb-blue"></div>
      <div class="orb orb-purple"></div>

      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center mb-3">TRUSTED ECOSYSTEM</div>
        <h1 class="hero-title text-white mb-6">
          Our <span class="glow-text text-gradient">Clients</span>
        </h1>
        <p class="hero-subtext text-grey mx-auto">
          We build reliable partnership integrations and deploy robust systems for leading government institutions and corporates.
        </p>
      </v-container>
    </section>

    <!-- CLIENT DETAILS -->
    <section class="py-16">
      <v-container style="max-width:1200px">
        <!-- Gov Clients -->
        <div class="mb-20">
          <h2 class="text-h4 text-white font-weight-bold mb-10 text-center position-relative">
            Government Sector
            <div class="header-underline"></div>
          </h2>
          <v-row justify="center">
            <v-col cols="12" md="4" v-for="c in govClients" :key="c.name" class="mb-6">
              <div class="glass-card client-card gov-card pa-8 text-center d-flex flex-column align-center justify-center h-100 position-relative overflow-hidden">
                <div class="card-gradient-indicator" style="background: linear-gradient(90deg, #00E5FF, transparent);"></div>
                <div class="mb-6" style="height: 100px; display: flex; align-items: center; justify-content: center;">
                  <img :src="c.logo" :alt="c.name" style="max-height: 100%; max-width: 100%; object-fit: contain;" />
                </div>
                <h3 class="text-h6 text-white font-weight-bold mb-2">{{ c.name }}</h3>
                <p class="text-caption text-grey mb-0">{{ c.role }}</p>
                <div class="mt-6 w-100" v-if="c.link">
                  <v-btn variant="outlined" color="#00E5FF" size="small" block @click="$router.push(c.link)" class="font-weight-bold" style="text-transform: none; border-radius: 6px;">View Details</v-btn>
                </div>
              </div>
            </v-col>
          </v-row>
        </div>

        <!-- Corporate Partners -->
        <div class="mb-20">
          <h2 class="text-h4 text-white font-weight-bold mb-10 text-center position-relative">
            Corporate Partners
            <div class="header-underline"></div>
          </h2>
          <v-row justify="center">
            <v-col cols="12" md="4" v-for="c in corpClients" :key="c.name" class="mb-6">
              <div class="glass-card client-card corp-card pa-8 text-center d-flex flex-column align-center justify-center h-100 position-relative overflow-hidden">
                <div class="card-gradient-indicator" style="background: linear-gradient(90deg, #7C4DFF, transparent);"></div>
                <div class="mb-6" style="height: 100px; display: flex; align-items: center; justify-content: center;">
                  <img :src="c.logo" :alt="c.name" style="max-height: 100%; max-width: 100%; object-fit: contain;" />
                </div>
                <h3 class="text-h6 text-white font-weight-bold mb-2">{{ c.name }}</h3>
                <p class="text-caption text-grey mb-0">{{ c.role }}</p>
                <div class="mt-6 w-100" v-if="c.link">
                  <v-btn variant="outlined" color="#7C4DFF" size="small" block @click="$router.push(c.link)" class="font-weight-bold" style="text-transform: none; border-radius: 6px;">View Details</v-btn>
                </div>
              </div>
            </v-col>
          </v-row>
        </div>


      </v-container>
    </section>
  </div>
</template>

<script setup>
import clientsBg from '../assets/hero/clients.png'
import telanganaPoliceImg from '../assets/clients/telangana_police.png'
import telanganaHousingImg from '../assets/clients/telangana_housing.png'
import rajasthanPhedImg from '../assets/clients/rajasthan_phed.png'
import ramkyImg from '../assets/clients/ramky.png'
import idreamImg from '../assets/clients/idream_media.png'

const govClients = [
  { name: 'Telangana State Police', role: 'Fleet Management & Fuel Dispensing Integration', logo: telanganaPoliceImg },
  { name: 'Telangana State Police Housing Corp', role: 'Construction ERP, Document & Legal Mgmt System', logo: telanganaHousingImg },
  { name: 'Rajasthan State PHED', role: 'Water Infrastructure Smart Audits & Dashboards', logo: rajasthanPhedImg }
]
const corpClients = [
  { name: 'Ramky Group', role: 'Enterprise Asset & Infrastructure Portal Management', logo: ramkyImg },
  { name: 'iDream Media', role: 'Omnichannel Digital Broadcast & Media Cloud Management', logo: idreamImg }
]

</script>

<style scoped>
.clients-page {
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

/* Client Card */
.client-card {
  border: 1px solid rgba(255,255,255,0.04);
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
  background: rgba(255,255,255,0.01);
  cursor: pointer;
}
.client-card:hover {
  transform: translateY(-5px);
  background: rgba(255,255,255,0.02);
}
.gov-card:hover {
  border-color: rgba(0, 229, 255, 0.2);
  box-shadow: 0 15px 35px rgba(0, 229, 255, 0.08);
}
.corp-card:hover {
  border-color: rgba(124, 77, 255, 0.2);
  box-shadow: 0 15px 35px rgba(124, 77, 255, 0.08);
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
.client-card:hover .card-gradient-indicator {
  opacity: 1;
}

.client-icon-circle {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.02);
  border: 1px solid rgba(255,255,255,0.05);
  display: flex;
  align-items: center;
  justify-content: center;
}


.avatar-placeholder {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: linear-gradient(135deg, #00E5FF 0%, #7C4DFF 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #07091a;
  font-weight: 800;
  font-size: 1.2rem;
}
</style>