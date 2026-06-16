<template>
  <div class="project-detail-page" style="background: #07091a; min-height: 100vh; padding-bottom: 60px;">
    <v-container style="max-width:1200px; padding-top: 40px;">
      
      <!-- Back Button -->
      <v-btn variant="text" prepend-icon="mdi-arrow-left" @click="$router.back()" class="mb-6 font-weight-bold" color="white" style="text-transform: none; letter-spacing: normal;">
        Back to Portfolio
      </v-btn>

      <!-- Hero Banner -->
      <div class="project-hero mb-8 position-relative overflow-hidden" style="border-radius: 16px; min-height: 280px; display: flex; align-items: flex-end; padding: 40px;">
        <div class="hero-bg" :style="{ backgroundImage: `url(${bannerImg})` }"></div>
        <div class="hero-overlay"></div>
        
        <div class="position-relative z-10 w-100">
          <v-chip color="cyan-lighten-3" variant="flat" size="small" class="mb-4 font-weight-bold" style="border-radius: 4px; opacity: 0.9;">GOVERNMENT</v-chip>
          <h1 class="text-white font-weight-black mb-2" style="font-size: 3rem; text-shadow: 0 4px 10px rgba(0,0,0,0.5);">Construction ERP</h1>
          <div class="text-white text-h6" style="opacity: 0.9; text-shadow: 0 2px 4px rgba(0,0,0,0.5);">TS Police Housing Corp</div>
        </div>
      </div>

      <v-row>
        <!-- Left Column -->
        <v-col cols="12" md="8">
          
          <!-- Project Overview -->
          <v-card class="mb-6 pa-8" elevation="0" style="border-radius: 12px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05);">
            <h2 class="text-h5 font-weight-bold mb-4 text-white">Project Overview</h2>
            <p class="text-grey" style="line-height: 1.8;">
              A specialized ERP solution tailored for infrastructure developers and construction firms. It integrates project management, supply chain, and financial accounting into a single platform, ensuring projects are delivered on time and within budget while maintaining high quality standards.
            </p>
          </v-card>

          <!-- Key Features -->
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

        <!-- Right Column -->
        <v-col cols="12" md="4">
          
          <!-- Technologies Used -->
          <v-card class="mb-6 pa-6" elevation="0" style="border-radius: 12px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05);">
            <h3 class="text-h6 font-weight-bold mb-4 text-white">Technologies Used</h3>
            <div class="d-flex flex-wrap gap-2">
              <v-chip v-for="tech in technologies" :key="tech" variant="tonal" color="#00E5FF" size="small" class="font-weight-medium text-white">{{ tech }}</v-chip>
            </div>
          </v-card>

          <!-- CTA Box -->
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
import bannerImg from '../../assets/projects/construction_erp.png'

const technologies = ['ASP.NET Core 8', 'Entity Framework', 'SQL Server', 'Azure Cloud', 'Azure Blob Storage', 'Power BI', 'Flutter', 'Dart', 'SignalR', 'Docker']

const features = [
  { title: 'Project Planning & Scheduling', desc: 'Advanced Gantt charts, Critical Path Method (CPM), and milestone tracking for multi-site projects.' },
  { title: 'Material & Inventory Management', desc: 'End-to-end tracking of material requisition, purchase orders, GRN, stock transfers, and consumption analysis.' },
  { title: 'Subcontractor Management', desc: 'Digital work orders, measurement book (MB) recording, and automated bill processing for contractors.' },
  { title: 'Site Progress Monitoring', desc: 'Mobile app for site engineers to upload daily progress reports (DPR) with geo-tagged photos.' },
  { title: 'Financial Costing & Budgeting', desc: 'Real-time tracking of Budget vs. Actuals, cash flow management, and project profitability analysis.' },
  { title: 'Labor Management', desc: 'Biometric attendance integration and wage calculation for daily wagers and contractual labor.' }
]
</script>

<style scoped>
.hero-bg {
  position: absolute;
  top: 0; left: 0; width: 100%; height: 100%;
  background-size: cover;
  background-position: center;
  z-index: 1;
}
.hero-overlay {
  position: absolute;
  top: 0; left: 0; width: 100%; height: 100%;
  background: linear-gradient(to right, rgba(11, 17, 32, 0.9) 0%, rgba(11, 17, 32, 0.4) 100%);
  z-index: 2;
}
.gap-2 {
  gap: 8px;
}
</style>
