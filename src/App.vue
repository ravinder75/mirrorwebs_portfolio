<template>
  <v-app style="background:#07091A">
    <!-- Navbar -->
    <v-app-bar flat class="glass-nav" height="72" :elevation="0">
      <div class="navbar-inner d-flex align-center w-100 px-6 px-lg-12">
        <!-- Logo -->
        <router-link to="/" class="logo-link d-flex align-center text-decoration-none">
          <div class="logo-icon mr-2">
            <svg width="36" height="36" viewBox="0 0 36 36" fill="none">
              <rect width="36" height="36" rx="8" fill="url(#logoGrad)"/>
              <path d="M8 18L18 8L28 18L18 28L8 18Z" fill="white" opacity="0.9"/>
              <path d="M13 18L18 13L23 18L18 23L13 18Z" fill="url(#logoGrad2)"/>
              <defs>
                <linearGradient id="logoGrad" x1="0" y1="0" x2="36" y2="36">
                  <stop offset="0%" stop-color="#00E5FF"/>
                  <stop offset="100%" stop-color="#7C4DFF"/>
                </linearGradient>
                <linearGradient id="logoGrad2" x1="0" y1="0" x2="36" y2="36">
                  <stop offset="0%" stop-color="#00E5FF"/>
                  <stop offset="100%" stop-color="#7C4DFF"/>
                </linearGradient>
              </defs>
            </svg>
          </div>
          <span class="logo-text">Mirror<span class="text-cyan">webs</span></span>
        </router-link>

        <v-spacer></v-spacer>

        <!-- Desktop Nav -->
        <nav class="d-none d-lg-flex align-center gap-1">
          <router-link to="/" class="nav-link" :class="{ active: $route.path === '/' }">Home</router-link>

          <!-- Products Dropdown Menu -->
          <v-menu open-on-hover close-delay="100" class="products-menu" transition="slide-y-transition">
            <template v-slot:activator="{ props }">
              <span v-bind="props" class="nav-link dropdown-activator" :class="{ active: $route.path.startsWith('/products') }">
                Buy Products
                <v-icon icon="mdi-chevron-down" size="14" class="ml-1"></v-icon>
              </span>
            </template>
            <v-list class="glass-dropdown-list pa-2 mt-2" width="360">
              <v-list-item to="/products/anpr" class="dropdown-item py-2" rounded="lg">
                <template v-slot:prepend>
                  <v-icon icon="mdi-camera-iris" color="primary" class="mr-3"></v-icon>
                </template>
                <v-list-item-title class="text-white font-weight-bold" style="font-size:0.88rem">ANPR System</v-list-item-title>
                <v-list-item-subtitle class="text-grey" style="font-size:0.72rem">Automatic Number Plate Recognition</v-list-item-subtitle>
              </v-list-item>
              <v-list-item to="/products/face-recognition" class="dropdown-item py-2" rounded="lg">
                <template v-slot:prepend>
                  <v-icon icon="mdi-face-recognition" color="secondary" class="mr-3"></v-icon>
                </template>
                <v-list-item-title class="text-white font-weight-bold" style="font-size:0.88rem">Face Recognition</v-list-item-title>
                <v-list-item-subtitle class="text-grey" style="font-size:0.72rem">AI Real-time Identity Matching</v-list-item-subtitle>
              </v-list-item>
              <v-list-item to="/products/crowd-vehicle-intelligence" class="dropdown-item py-2" rounded="lg">
                <template v-slot:prepend>
                  <v-icon icon="mdi-account-group-outline" color="primary" class="mr-3"></v-icon>
                </template>
                <v-list-item-title class="text-white font-weight-bold" style="font-size:0.88rem">Crowd & Vehicle Intelligence</v-list-item-title>
                <v-list-item-subtitle class="text-grey" style="font-size:0.72rem">Real-time Public Safety & Traffic Analytics</v-list-item-subtitle>
              </v-list-item>
              <v-list-item to="/products/fuel-station-safety" class="dropdown-item py-2" rounded="lg">
                <template v-slot:prepend>
                  <v-icon icon="mdi-gas-station" color="secondary" class="mr-3"></v-icon>
                </template>
                <v-list-item-title class="text-white font-weight-bold" style="font-size:0.88rem">Fuel Station Safety</v-list-item-title>
                <v-list-item-subtitle class="text-grey" style="font-size:0.72rem">Intelligent Nozzle & Spill Surveillance</v-list-item-subtitle>
              </v-list-item>
              <v-list-item to="/products/traffic-violation-detection" class="dropdown-item py-2" rounded="lg">
                <template v-slot:prepend>
                  <v-icon icon="mdi-alert-octagon-outline" color="primary" class="mr-3"></v-icon>
                </template>
                <v-list-item-title class="text-white font-weight-bold" style="font-size:0.88rem">Smart Traffic Violation</v-list-item-title>
                <v-list-item-subtitle class="text-grey" style="font-size:0.72rem">Red-light, Wrong-side, & Helmet Detection</v-list-item-subtitle>
              </v-list-item>
              <v-list-item to="/products/smart-attendance" class="dropdown-item py-2" rounded="lg">
                <template v-slot:prepend>
                  <v-icon icon="mdi-badge-account-horizontal-outline" color="secondary" class="mr-3"></v-icon>
                </template>
                <v-list-item-title class="text-white font-weight-bold" style="font-size:0.88rem">Smart Attendance System</v-list-item-title>
                <v-list-item-subtitle class="text-grey" style="font-size:0.72rem">Real-time Face Biometric Employee In/Out</v-list-item-subtitle>
              </v-list-item>
              <v-list-item to="/products/college-erp" class="dropdown-item py-2" rounded="lg">
                <template v-slot:prepend>
                  <v-icon icon="mdi-school-outline" color="primary" class="mr-3"></v-icon>
                </template>
                <v-list-item-title class="text-white font-weight-bold" style="font-size:0.88rem">AI College ERP</v-list-item-title>
                <v-list-item-subtitle class="text-grey" style="font-size:0.72rem">Integrated Student & Educational Management</v-list-item-subtitle>
              </v-list-item>
            </v-list>
          </v-menu>

          <router-link
            v-for="item in navItems.slice(1)"
            :key="item.label"
            :to="item.path"
            class="nav-link"
            :class="{ active: $route.path === item.path }"
          >{{ item.label }}</router-link>
        </nav>

        <!-- Mobile Menu -->
        <v-app-bar-nav-icon
          class="d-flex d-lg-none"
          color="white"
          @click="drawer = !drawer"
        ></v-app-bar-nav-icon>
      </div>
    </v-app-bar>

    <!-- Mobile Drawer -->
    <v-navigation-drawer v-model="drawer" location="right" temporary class="mobile-drawer" width="280">
      <div class="pa-6">
        <div class="logo-link d-flex align-center mb-8">
          <div class="logo-icon mr-2">
            <svg width="32" height="32" viewBox="0 0 36 36" fill="none">
              <rect width="36" height="36" rx="8" fill="url(#logoGradM)"/>
              <path d="M8 18L18 8L28 18L18 28L8 18Z" fill="white" opacity="0.9"/>
              <path d="M13 18L18 13L23 18L18 23L13 18Z" fill="url(#logoGrad2M)"/>
              <defs>
                <linearGradient id="logoGradM" x1="0" y1="0" x2="36" y2="36">
                  <stop offset="0%" stop-color="#00E5FF"/>
                  <stop offset="100%" stop-color="#7C4DFF"/>
                </linearGradient>
                <linearGradient id="logoGrad2M" x1="0" y1="0" x2="36" y2="36">
                  <stop offset="0%" stop-color="#00E5FF"/>
                  <stop offset="100%" stop-color="#7C4DFF"/>
                </linearGradient>
              </defs>
            </svg>
          </div>
          <span class="logo-text">Mirror<span class="text-cyan">webs</span></span>
        </div>
        
        <router-link to="/" class="mobile-nav-link" @click="drawer = false">
          <v-icon icon="mdi-home" size="18" class="mr-3" color="primary"></v-icon>
          Home
        </router-link>

        <!-- Mobile Products Section -->
        <div class="mobile-nav-section-title px-4 py-2 mt-4 text-uppercase text-caption font-weight-black text-cyan">Buy Products</div>
        <router-link to="/products/anpr" class="mobile-nav-link pl-8" @click="drawer = false">
          <v-icon icon="mdi-camera-iris" size="18" class="mr-3" color="primary"></v-icon>
          ANPR System
        </router-link>
        <router-link to="/products/face-recognition" class="mobile-nav-link pl-8" @click="drawer = false">
          <v-icon icon="mdi-face-recognition" size="18" class="mr-3" color="secondary"></v-icon>
          Face Recognition
        </router-link>
        <router-link to="/products/crowd-vehicle-intelligence" class="mobile-nav-link pl-8" @click="drawer = false">
          <v-icon icon="mdi-account-group-outline" size="18" class="mr-3" color="primary"></v-icon>
          Crowd & Vehicle Intelligence
        </router-link>
        <router-link to="/products/fuel-station-safety" class="mobile-nav-link pl-8" @click="drawer = false">
          <v-icon icon="mdi-gas-station" size="18" class="mr-3" color="secondary"></v-icon>
          Fuel Station Safety
        </router-link>
        <router-link to="/products/traffic-violation-detection" class="mobile-nav-link pl-8" @click="drawer = false">
          <v-icon icon="mdi-alert-octagon-outline" size="18" class="mr-3" color="primary"></v-icon>
          Smart Traffic Violation
        </router-link>
        <router-link to="/products/smart-attendance" class="mobile-nav-link pl-8" @click="drawer = false">
          <v-icon icon="mdi-badge-account-horizontal-outline" size="18" class="mr-3" color="secondary"></v-icon>
          Smart Attendance System
        </router-link>
        <router-link to="/products/college-erp" class="mobile-nav-link pl-8" @click="drawer = false">
          <v-icon icon="mdi-school-outline" size="18" class="mr-3" color="primary"></v-icon>
          AI College ERP
        </router-link>

        <div class="mobile-nav-section-title px-4 py-2 mt-4 text-uppercase text-caption font-weight-black text-grey">Company</div>
        <router-link
          v-for="item in navItems.slice(1)"
          :key="item.label"
          :to="item.path"
          class="mobile-nav-link"
          @click="drawer = false"
        >
          <v-icon :icon="item.icon" size="18" class="mr-3" color="primary"></v-icon>
          {{ item.label }}
        </router-link>
      </div>
    </v-navigation-drawer>

    <!-- Page Content -->
    <v-main style="background:#07091A; padding-top:72px">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
      <SiteFooter />
    </v-main>
  </v-app>
</template>

<script setup>
import { ref } from 'vue'
import SiteFooter from './components/SiteFooter.vue'

const drawer = ref(false)
const navItems = [
  { label: 'Home', path: '/', icon: 'mdi-home' },
  { label: 'Industries', path: '/industries', icon: 'mdi-domain' },
  { label: 'Services', path: '/services', icon: 'mdi-cog' },
  { label: 'Technologies', path: '/technologies', icon: 'mdi-code-braces' },
  { label: 'Discover', path: '/discover', icon: 'mdi-compass' },
  { label: 'Clients', path: '/clients', icon: 'mdi-account-group' },
  { label: 'Portfolio', path: '/portfolio', icon: 'mdi-briefcase' },
  { label: 'Contact', path: '/contact', icon: 'mdi-email' },
]
</script>


<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

*, *::before, *::after { box-sizing: border-box; }

body {
  margin: 0;
  font-family: 'Inter', sans-serif !important;
  background: #07091A;
  overflow-x: hidden;
}

::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #07091A; }
::-webkit-scrollbar-thumb { background: #7C4DFF; border-radius: 3px; }

/* Navbar */
.glass-nav {
  background: rgba(7, 9, 26, 0.85) !important;
  backdrop-filter: blur(20px) !important;
  border-bottom: 1px solid rgba(255,255,255,0.06) !important;
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  z-index: 1000 !important;
}
.navbar-inner { max-width: 1400px; margin: 0 auto; width: 100%; }

.logo-link { text-decoration: none !important; }
.logo-icon { flex-shrink: 0; }
.logo-text {
  font-family: 'Inter', sans-serif !important;
  font-size: 1.25rem;
  font-weight: 800;
  color: white;
  letter-spacing: -0.02em;
}
.text-cyan { color: #00E5FF !important; }

.nav-link {
  text-decoration: none;
  color: rgba(255,255,255,0.65);
  font-size: 0.82rem;
  font-weight: 500;
  letter-spacing: 0.03em;
  padding: 6px 12px;
  border-radius: 6px;
  transition: all 0.2s ease;
  white-space: nowrap;
}
.nav-link:hover { color: #00E5FF; background: rgba(0,229,255,0.08); }
.nav-link.active { color: #00E5FF; background: rgba(0,229,255,0.1); }
.dropdown-activator { cursor: pointer; display: inline-flex; align-items: center; }
.glass-dropdown-list {
  background: rgba(10, 13, 35, 0.95) !important;
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255,255,255,0.08) !important;
  border-radius: 12px !important;
  box-shadow: 0 10px 30px rgba(0,0,0,0.5) !important;
}
.dropdown-item {
  transition: all 0.2s ease;
}
.dropdown-item:hover {
  background: rgba(0, 229, 255, 0.08) !important;
}
.mobile-nav-section-title {
  font-size: 0.68rem;
  letter-spacing: 0.1em;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}
.gap-1 { gap: 4px; }


.mobile-drawer {
  background: rgba(10, 13, 35, 0.98) !important;
  backdrop-filter: blur(20px);
  border-left: 1px solid rgba(255,255,255,0.08) !important;
}
.mobile-nav-link {
  display: flex;
  align-items: center;
  text-decoration: none;
  color: rgba(255,255,255,0.75);
  font-size: 0.95rem;
  font-weight: 500;
  padding: 12px 16px;
  border-radius: 10px;
  margin-bottom: 4px;
  transition: all 0.2s ease;
}
.mobile-nav-link:hover { background: rgba(0,229,255,0.08); color: #00E5FF; }

/* Global typography */
.section-title {
  font-family: 'Inter', sans-serif !important;
  font-weight: 800 !important;
  letter-spacing: -0.03em !important;
}
.section-subtitle {
  color: rgba(255,255,255,0.55);
  line-height: 1.7 !important;
}

/* Page transitions */
.fade-enter-active, .fade-leave-active { transition: opacity 0.3s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; }

/* Glass cards */
.glass-card {
  background: rgba(255,255,255,0.04) !important;
  backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.08) !important;
  border-radius: 20px !important;
  transition: all 0.3s ease !important;
}
.glass-card:hover {
  border-color: rgba(0,229,255,0.2) !important;
  background: rgba(255,255,255,0.06) !important;
  transform: translateY(-4px);
  box-shadow: 0 20px 60px rgba(0,0,0,0.3), 0 0 30px rgba(0,229,255,0.05) !important;
}

/* Glow text */
.glow-text {
  background: linear-gradient(135deg, #ffffff 0%, #a5c4f3 50%, #00E5FF 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.glow-text-purple {
  background: linear-gradient(135deg, #ffffff 0%, #c4a5f3 50%, #7C4DFF 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

/* Buttons */
.btn-primary {
  background: linear-gradient(90deg, #00B4D8, #00E5FF) !important;
  color: #07091A !important;
  font-weight: 700 !important;
  border-radius: 10px !important;
  text-transform: none !important;
  letter-spacing: 0.01em !important;
  transition: all 0.3s ease !important;
  font-family: 'Inter', sans-serif !important;
}
.btn-primary:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 12px 30px rgba(0,229,255,0.35) !important;
}
.btn-outline {
  border: 1.5px solid rgba(255,255,255,0.25) !important;
  color: white !important;
  background: rgba(255,255,255,0.04) !important;
  border-radius: 10px !important;
  text-transform: none !important;
  font-weight: 600 !important;
  backdrop-filter: blur(8px);
  transition: all 0.3s ease !important;
  font-family: 'Inter', sans-serif !important;
}
.btn-outline:hover {
  border-color: rgba(0,229,255,0.5) !important;
  background: rgba(0,229,255,0.06) !important;
  transform: translateY(-2px) !important;
}
.btn-purple {
  background: linear-gradient(90deg, #7C4DFF, #9C6EFF) !important;
  color: white !important;
  font-weight: 700 !important;
  border-radius: 10px !important;
  text-transform: none !important;
  font-family: 'Inter', sans-serif !important;
}

/* Section patterns */
.section-label {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: #00E5FF;
  margin-bottom: 16px;
}
.section-label::before {
  content: '';
  display: block;
  width: 24px;
  height: 2px;
  background: #00E5FF;
  border-radius: 1px;
}

/* Orb backgrounds */
.orb {
  position: absolute;
  border-radius: 50%;
  filter: blur(80px);
  opacity: 0.25;
  pointer-events: none;
}
.orb-blue { background: #00E5FF; }
.orb-purple { background: #7C4DFF; }
.orb-pink { background: #FF4081; }

/* Footer */
.site-footer {
  background: rgba(5, 7, 20, 0.95);
  border-top: 1px solid rgba(255,255,255,0.06);
}

/* Tag chips */
.tag-chip {
  display: inline-flex;
  align-items: center;
  padding: 4px 12px;
  background: rgba(0,229,255,0.1);
  border: 1px solid rgba(0,229,255,0.2);
  border-radius: 100px;
  font-size: 0.72rem;
  font-weight: 600;
  color: #00E5FF;
  letter-spacing: 0.05em;
}
.tag-chip.purple {
  background: rgba(124,77,255,0.1);
  border-color: rgba(124,77,255,0.3);
  color: #C4A5FF;
}

/* Page Hero Banner */
.page-hero {
  min-height: 360px;
  display: flex;
  align-items: center;
  position: relative;
  overflow: hidden;
}
.page-hero-bg {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(0,229,255,0.05) 0%, rgba(124,77,255,0.08) 100%);
}
.page-hero-grid {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);
  background-size: 60px 60px;
}

/* Misc helpers */
.w-100 { width: 100% !important; }
.mw-700 { max-width: 700px; }
.mw-900 { max-width: 900px; }

/* Responsive Mobile Adjustments */
@media (max-width: 960px) {
  .py-20 { padding-top: 56px !important; padding-bottom: 56px !important; }
  .py-24 { padding-top: 64px !important; padding-bottom: 64px !important; }
  .page-hero { min-height: auto; padding-top: 60px !important; padding-bottom: 40px !important; }
  .hero-title { font-size: 2.5rem !important; line-height: 1.2 !important; }
  .section-title { font-size: 2.2rem !important; line-height: 1.2 !important; }
  .hero-image-wrap { margin-top: 32px; }
  .glass-card { padding: 20px !important; }
  .video-simulation-wrap { height: auto !important; min-height: 240px; }
}

@media (max-width: 600px) {
  .py-20 { padding-top: 48px !important; padding-bottom: 48px !important; }
  .py-24 { padding-top: 56px !important; padding-bottom: 56px !important; }
  .page-hero { padding-top: 40px !important; padding-bottom: 32px !important; }
  .hero-title { font-size: 2rem !important; }
  .section-title { font-size: 1.8rem !important; }
  .section-label { font-size: 0.65rem; }
  .section-subtitle { font-size: 0.9rem !important; line-height: 1.6 !important; }
  
  /* Make large hero buttons full width on small mobile devices */
  .v-btn.px-8 { width: 100%; margin-bottom: 8px; }
  .gap-4 { gap: 8px !important; }
  
  .glass-card { padding: 16px !important; }
}
</style>
