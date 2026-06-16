<template>
  <div class="products-master-page">
    
    <!-- Hero / Header -->
    <section class="pt-16 pb-8" style="background: #07091A; position: relative;">
      <div class="hero-bg-overlay"></div>
      <v-container class="position-relative z-10 text-center mt-8">
        <div class="section-label justify-center mb-4">OUR SUITE</div>
        <h1 class="text-h2 font-weight-black text-white mb-4">Enterprise <span class="text-cyan">Products</span></h1>
        <p class="text-grey text-h6 max-w-600 mx-auto">Explore our high-performance AI solutions designed to automate operations and enhance security.</p>
      </v-container>
    </section>

    <!-- Sticky Tabs -->
    <div class="sticky-tabs-container">
      <v-container class="pa-0" style="max-width: 1400px;">
        <v-tabs v-model="activeTab" bg-color="transparent" color="cyan" align-tabs="center" class="modern-tabs" show-arrows>
          <v-tab value="anpr" class="tab-item"><v-icon start icon="mdi-car-connected" size="20"></v-icon> ANPR System</v-tab>
          <v-tab value="face" class="tab-item"><v-icon start icon="mdi-face-recognition" size="20"></v-icon> Face Recognition</v-tab>
          <v-tab value="crowd" class="tab-item"><v-icon start icon="mdi-account-group" size="20"></v-icon> Crowd AI</v-tab>
          <v-tab value="fuel" class="tab-item"><v-icon start icon="mdi-gas-station" size="20"></v-icon> Fuel Safety</v-tab>
          <v-tab value="traffic" class="tab-item"><v-icon start icon="mdi-traffic-light" size="20"></v-icon> Traffic Violation</v-tab>
          <v-tab value="attendance" class="tab-item"><v-icon start icon="mdi-clock-check-outline" size="20"></v-icon> Smart Attendance</v-tab>
          <v-tab value="college" class="tab-item"><v-icon start icon="mdi-school-outline" size="20"></v-icon> College ERP</v-tab>
        </v-tabs>
      </v-container>
    </div>

    <!-- Window Contents -->
    <v-window v-model="activeTab" class="product-window" :touch="{ left: null, right: null }">
      <v-window-item value="anpr"><AnprProductPage /></v-window-item>
      <v-window-item value="face"><FaceRecognitionProductPage /></v-window-item>
      <v-window-item value="crowd"><CrowdVehicleIntelligenceProductPage /></v-window-item>
      <v-window-item value="fuel"><FuelStationSafetyProductPage /></v-window-item>
      <v-window-item value="traffic"><TrafficViolationProductPage /></v-window-item>
      <v-window-item value="attendance"><SmartAttendanceProductPage /></v-window-item>
      <v-window-item value="college"><CollegeErpProductPage /></v-window-item>
    </v-window>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import AnprProductPage from './products/AnprProductPage.vue'
import FaceRecognitionProductPage from './products/FaceRecognitionProductPage.vue'
import CrowdVehicleIntelligenceProductPage from './products/CrowdVehicleIntelligenceProductPage.vue'
import FuelStationSafetyProductPage from './products/FuelStationSafetyProductPage.vue'
import TrafficViolationProductPage from './products/TrafficViolationProductPage.vue'
import SmartAttendanceProductPage from './products/SmartAttendanceProductPage.vue'
import CollegeErpProductPage from './products/CollegeErpProductPage.vue'

const activeTab = ref('anpr')
</script>

<style scoped>
.products-master-page {
  background: #07091a;
  min-height: 100vh;
}
.hero-bg-overlay {
  position: absolute;
  top: 0; left: 0; width: 100%; height: 100%;
  background: radial-gradient(circle at 50% 100%, rgba(0, 229, 255, 0.08) 0%, transparent 60%);
  pointer-events: none;
}
.sticky-tabs-container {
  position: sticky;
  top: 64px; /* Assumes app bar is 64px */
  z-index: 50;
  background: rgba(7, 9, 26, 0.85);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-top: 1px solid rgba(255,255,255,0.05);
  border-bottom: 1px solid rgba(255,255,255,0.1);
  box-shadow: 0 10px 40px rgba(0,0,0,0.5);
}
.modern-tabs {
  height: 64px;
}
:deep(.v-slide-group__content) {
  justify-content: center;
}
.tab-item {
  text-transform: none !important;
  font-weight: 600 !important;
  font-size: 0.95rem !important;
  letter-spacing: 0.5px;
  color: rgba(255,255,255,0.5);
  padding: 0 28px !important;
  transition: all 0.3s ease;
}
.tab-item:hover {
  color: rgba(255,255,255,0.9);
  background: rgba(255,255,255,0.03);
}
:deep(.v-tab--selected) {
  color: #00E5FF !important;
  background: linear-gradient(180deg, rgba(0, 229, 255, 0) 0%, rgba(0, 229, 255, 0.12) 100%);
  border-bottom: 2px solid #00E5FF;
}
.max-w-600 {
  max-width: 600px;
}
.product-window {
  min-height: 80vh;
}

/* Ensure nested product pages do not overlap stickiness */
:deep(.product-page) {
  padding-top: 24px;
}
</style>
