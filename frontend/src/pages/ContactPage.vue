<template>
  <div class="contact-page pb-16">
    <!-- HERO SECTION -->
    <section class="page-hero hero-viewport">
      <div class="hero-bg-image" :style="{ backgroundImage: `url(${contactBg})` }"></div>
      <div class="hero-radial-overlay"></div>
      <div class="hero-grid-perspective"></div>
      
      <!-- Glowing Orbs -->
      <div class="orb orb-blue"></div>
      <div class="orb orb-purple"></div>

      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <div class="section-label justify-center mb-3">GET IN TOUCH</div>
        <h1 class="hero-title text-white mb-6">
          Contact <span class="glow-text text-gradient">Us</span>
        </h1>
        <p class="hero-subtext text-grey mx-auto">
          Let's discuss how we can build high-end AI, IoT, or enterprise scale applications for your operations.
        </p>
      </v-container>
    </section>

    <!-- FORM AND DETAILS -->
    <section class="py-16">
      <v-container style="max-width:1200px">
        <v-row class="gap-row">
          <!-- Information Column -->
          <v-col cols="12" lg="5" class="pr-lg-12">
            <h2 class="text-h3 font-weight-bold text-white mb-6">Let's Connect</h2>
            <p class="text-grey mb-12 text-subtitle-1 font-weight-light" style="line-height:1.8;">
              Have an innovative product roadmap, custom software requirements, or general integration questions? Reach out to us.
            </p>
            
            <div class="contact-detail-card d-flex align-start pa-6 mb-6 position-relative overflow-hidden">
              <div class="card-gradient-indicator" style="background: linear-gradient(90deg, #00E5FF, transparent);"></div>
              <div class="contact-icon-circle mr-4">
                <v-icon icon="mdi-map-marker-outline" color="#00E5FF" size="28"></v-icon>
              </div>
              <div>
                <h4 class="text-h6 text-white font-weight-bold mb-2">Our Office</h4>
                <p class="text-grey mb-0" style="line-height:1.6; font-size:0.95rem;">
                  H.no.3-127/39/2, Manikanta Nagar,<br>
                  Boduppal, Hyderabad, Telangana,<br>
                  India, 500092
                </p>
              </div>
            </div>
            
            <div class="contact-detail-card d-flex align-start pa-6 mb-6 position-relative overflow-hidden">
              <div class="card-gradient-indicator" style="background: linear-gradient(90deg, #7C4DFF, transparent);"></div>
              <div class="contact-icon-circle mr-4">
                <v-icon icon="mdi-email-outline" color="#7C4DFF" size="28"></v-icon>
              </div>
              <div>
                <h4 class="text-h6 text-white font-weight-bold mb-2">Email Address</h4>
                <p class="text-grey mb-0" style="font-size:0.95rem;">
                  <a href="mailto:mirrorwebs@gmail.com" class="contact-link">mirrorwebs@gmail.com</a>
                </p>
              </div>
            </div>

            <div class="contact-detail-card d-flex align-start pa-6 position-relative overflow-hidden">
              <div class="card-gradient-indicator" style="background: linear-gradient(90deg, #00E676, transparent);"></div>
              <div class="contact-icon-circle mr-4">
                <v-icon icon="mdi-phone-outline" color="#00E676" size="28"></v-icon>
              </div>
              <div>
                <h4 class="text-h6 text-white font-weight-bold mb-2">Call Support</h4>
                <p class="text-grey mb-0" style="font-size:0.95rem;">
                  <a href="tel:+918977111142" class="contact-link">+91 8977111142</a>
                </p>
              </div>
            </div>
          </v-col>
          
          <!-- Form Column -->
          <v-col cols="12" lg="7" class="mt-8 mt-lg-0">
            <div class="glass-card contact-form-card pa-8 pa-md-12 position-relative overflow-hidden">
              <div class="card-gradient-indicator" style="background: linear-gradient(90deg, #00E5FF, #7C4DFF); opacity: 0.2;"></div>
              <div class="form-glow"></div>
              <h3 class="text-h4 text-white font-weight-bold mb-8 position-relative z-10">Send Us a Message</h3>
              
              <v-form @submit.prevent="submitForm" class="position-relative z-10">
                <v-row>
                  <v-col cols="12" md="6" class="py-2">
                    <v-text-field label="First Name" placeholder="John" variant="outlined" color="#00E5FF" class="custom-field" v-model="firstName" required></v-text-field>
                  </v-col>
                  <v-col cols="12" md="6" class="py-2">
                    <v-text-field label="Last Name" placeholder="Doe" variant="outlined" color="#00E5FF" class="custom-field" v-model="lastName" required></v-text-field>
                  </v-col>
                  <v-col cols="12" class="py-2">
                    <v-text-field label="Email Address" placeholder="john@example.com" type="email" variant="outlined" color="#00E5FF" class="custom-field" v-model="email" required></v-text-field>
                  </v-col>
                  <v-col cols="12" class="py-2">
                    <v-text-field label="Subject" placeholder="General Inquiry / Project Pitch" variant="outlined" color="#00E5FF" class="custom-field" v-model="subject" required></v-text-field>
                  </v-col>
                  <v-col cols="12" class="py-2">
                    <v-textarea label="Tell Us About Your Project" placeholder="Include timeline, budget constraints or technology requirements..." rows="4" variant="outlined" color="#00E5FF" class="custom-field" v-model="message" required></v-textarea>
                  </v-col>
                  <v-col cols="12" class="pt-4">
                    <v-btn block size="x-large" type="submit" class="btn-primary font-weight-bold" height="54" :loading="loading">
                      Send Message <v-icon icon="mdi-send" class="ml-2"></v-icon>
                    </v-btn>
                  </v-col>
                </v-row>
              </v-form>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import contactBg from '../assets/hero/contact.png'

const firstName = ref('')
const lastName = ref('')
const email = ref('')
const subject = ref('')
const message = ref('')
const loading = ref(false)

const submitForm = async () => {
  if (!firstName.value || !lastName.value || !email.value || !subject.value || !message.value) {
    alert('Please fill out all required fields in the contact form.')
    return
  }

  loading.value = true
  try {
    const response = await fetch('http://localhost:8000/api/contact', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        first_name: firstName.value,
        last_name: lastName.value,
        email: email.value,
        subject: subject.value,
        message: message.value,
      }),
    })

    if (!response.ok) {
      const errData = await response.json()
      throw new Error(errData.detail || 'Failed to submit form')
    }

    alert('Thank you! Message sent successfully. We will reach back to you within 24 hours.')
    
    // Clear inputs
    firstName.value = ''
    lastName.value = ''
    email.value = ''
    subject.value = ''
    message.value = ''
  } catch (error) {
    console.error('Error submitting contact form:', error)
    alert(`Could not send message: ${error.message || 'Server connection issue'}`)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.contact-page {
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

.contact-detail-card {
  background: rgba(255, 255, 255, 0.01);
  border: 1px solid rgba(255, 255, 255, 0.04);
  border-radius: 16px;
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.contact-detail-card:hover {
  border-color: rgba(255, 255, 255, 0.1);
  transform: translateY(-2px);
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
.contact-detail-card:hover .card-gradient-indicator {
  opacity: 1;
}

.contact-icon-circle {
  width: 52px;
  height: 52px;
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.02);
  border: 1px solid rgba(255,255,255,0.05);
  display: flex;
  align-items: center;
  justify-content: center;
}
.contact-link {
  color: #00E5FF;
  text-decoration: none;
  font-weight: 600;
}
.contact-link:hover {
  text-decoration: underline;
}

.contact-form-card {
  border: 1px solid rgba(255, 255, 255, 0.05);
  background: rgba(255,255,255,0.01);
}
.form-glow {
  position: absolute;
  top: -50px;
  right: -50px;
  width: 200px;
  height: 200px;
  background: radial-gradient(circle, rgba(0, 229, 255, 0.05) 0%, transparent 70%);
  pointer-events: none;
}

/* Custom styling for Vuetify inputs */
:deep(.custom-field .v-field) {
  background-color: rgba(255, 255, 255, 0.02) !important;
  border-radius: 10px !important;
}
:deep(.custom-field .v-field__outline) {
  --v-field-border-opacity: 0.15;
}
:deep(.custom-field .v-field--focused .v-field__outline) {
  --v-field-border-opacity: 0.8;
}
</style>