<template>
  <div class="project-detail-page" style="background: #07091a; min-height: 100vh; padding-bottom: 60px;">
    <v-container style="max-width:1200px; padding-top: 40px;">
      <v-btn variant="text" prepend-icon="mdi-arrow-left" @click="$router.back()" class="mb-6 font-weight-bold" color="white" style="text-transform: none; letter-spacing: normal;">
        Back to Portfolio
      </v-btn>
      <div class="project-hero mb-8 position-relative overflow-hidden" style="border-radius: 16px; min-height: 280px; display: flex; align-items: flex-end; padding: 40px;">
        <div class="hero-bg" :style="{ backgroundImage: `url(${bannerImg})` }"></div>
        <div class="hero-overlay"></div>
        <div class="position-relative z-10 w-100">
          <v-chip color="cyan-lighten-3" variant="flat" size="small" class="mb-4 font-weight-bold" style="border-radius: 4px; opacity: 0.9;">ENTERPRISE</v-chip>
          <h1 class="text-white font-weight-black mb-2" style="font-size: 3rem; text-shadow: 0 4px 10px rgba(0,0,0,0.5);">Legal Management System</h1>
          <div class="text-white text-h6" style="opacity: 0.9; text-shadow: 0 2px 4px rgba(0,0,0,0.5);">Digital Court Proceedings</div>
        </div>
      </div>
      <v-row>
        <v-col cols="12" md="8">
          <v-card class="mb-6 pa-8" elevation="0" style="border-radius: 12px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05);">
            <h2 class="text-h5 font-weight-bold mb-4 text-white">Project Overview</h2>
            <p class="text-grey" style="line-height: 1.8;">
              A specialized case management workspace configured for legal departments. It automates case progression tracking, securely archives legal documentation with fine-grained access controls, and logs court hearing histories with intelligent scheduling notifications.
            </p>
          </v-card>
          <v-card class="pa-8" elevation="0" style="border-radius: 12px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05);">
            <h2 class="text-h5 font-weight-bold mb-6 text-white">Key Features</h2>
            <v-row>
              <v-col cols="12" sm="6" v-for="feat in features" :key="feat.title" class="mb-4 d-flex align-start">
                <v-icon icon="mdi-check-circle-outline" color="#00E5FF" class="mr-3 mt-1"></v-icon>
                <div>
                  <span class="font-weight-medium text-white">{{ feat.title }}:</span>
                  <span class="text-grey" style="line-height: 1.6;"> {{ feat.desc }}</span>
                </div>
              </v-col>
            </v-row>
          </v-card>
        </v-col>
        <v-col cols="12" md="4">
          <v-card class="mb-6 pa-6" elevation="0" style="border-radius: 12px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05);">
            <h3 class="text-h6 font-weight-bold mb-4 text-white">Technologies Used</h3>
            <div class="d-flex flex-wrap gap-2">
              <v-chip v-for="tech in technologies" :key="tech" variant="tonal" color="#00E5FF" size="small" class="font-weight-medium text-white">{{ tech }}</v-chip>
            </div>
          </v-card>
          <v-card class="pa-8 text-center" elevation="0" style="border-radius: 12px; background: linear-gradient(145deg, rgba(0,229,255,0.05) 0%, rgba(124,77,255,0.05) 100%); border: 1px solid rgba(0,229,255,0.15);">
            <h3 class="text-h6 font-weight-bold mb-3 text-white">Interested in a similar solution?</h3>
            <p class="text-grey text-body-2 mb-6">Let's discuss how we can help transform your business.</p>
            <v-btn block color="#00E5FF" class="text-black font-weight-bold" style="text-transform: none; border-radius: 8px;" height="44" @click="$router.push('/contact')">Contact Us</v-btn>
          </v-card>
        </v-col>
      </v-row>
    </v-container>
  </div>
</template>

<script setup>
import bannerImg from '../../assets/projects/legal_sys.png'
const technologies = ['Vue.js 3', 'Vuetify', 'Node.js', 'NestJS', 'PostgreSQL', 'ElasticSearch', 'AWS S3', 'AWS KMS (Encryption)', 'OCR Engine', 'Redis', 'Docker']
const features = [
  { title: 'Document Security', desc: 'Enterprise-grade document security architecture with strict role-based access permissions.' },
  { title: 'Automated Notifications', desc: 'Smart notification loops alerting lawyers and clients about upcoming court dates and filings.' },
  { title: 'History Logging', desc: 'Comprehensive, immutable history log for past cases, evidence submissions, and judge decisions.' },
  { title: 'Text-Searchable Archives', desc: 'Integrated text-searchable archive index for executing quick legal document search queries.' }
]
</script>

<style scoped>
.hero-bg { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background-size: cover; background-position: center; z-index: 1; }
.hero-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: linear-gradient(to right, rgba(11, 17, 32, 0.9) 0%, rgba(11, 17, 32, 0.4) 100%); z-index: 2; }
.gap-2 { gap: 8px; }
</style>
