import os

pages = {}

pages["HomePage.vue"] = """<template>
  <div class="home-page">
    <section class="page-hero" style="min-height: 100vh; position: relative; overflow: hidden; background: #07091A; display: flex; align-items: center;">
      <!-- Background Cyber-tech elements -->
      <div style="position:absolute; top:0; left:0; right:0; bottom:0; background: radial-gradient(circle at 50% 50%, rgba(0,229,255,0.05) 0%, rgba(7,9,26,1) 70%);"></div>
      <div style="position:absolute; top:0; left:0; width:100%; height:100%; background-image: linear-gradient(rgba(0, 229, 255, 0.03) 1px, transparent 1px), linear-gradient(90deg, rgba(0, 229, 255, 0.03) 1px, transparent 1px); background-size: 50px 50px; perspective: 1000px; transform-origin: 50% 100%; transform: rotateX(60deg) scale(2); opacity: 0.3;"></div>
      
      <!-- Glowing Orbs -->
      <div class="orb orb-blue" style="width:600px;height:600px;top:-200px;right:-100px;opacity:0.2; filter: blur(100px); background: #00E5FF; border-radius: 50%; position: absolute;"></div>
      <div class="orb orb-purple" style="width:700px;height:700px;bottom:-300px;left:-200px;opacity:0.15; filter: blur(120px); background: #7C4DFF; border-radius: 50%; position: absolute;"></div>
      
      <v-container style="max-width: 1400px; position: relative; z-index: 10;">
        <v-row align="center">
          <v-col cols="12" lg="6" class="text-left py-16">
            <h1 style="font-size: clamp(3rem, 5vw, 5rem); font-weight: 800; line-height: 1.1; color: white; margin-bottom: 24px;">
              Product<br>
              <span style="background: linear-gradient(90deg, #00E5FF, #7C4DFF); -webkit-background-clip: text; -webkit-text-fill-color: transparent; text-shadow: 0 0 30px rgba(0,229,255,0.3);">Development</span>
            </h1>
            <p style="font-size: 1.25rem; color: rgba(255,255,255,0.7); max-width: 500px; margin-bottom: 40px; line-height: 1.6;">
              End-to-end product engineering from ideation to launch and beyond.
            </p>
            <div class="d-flex flex-wrap gap-4">
              <v-btn size="x-large" style="background: linear-gradient(90deg, #00E5FF, #00B0FF); color: #000; font-weight: bold; border-radius: 8px; text-transform: none; padding: 0 32px;" height="56" @click="$router.push('/services')">
                Explore Services
              </v-btn>
              <v-btn size="x-large" variant="outlined" style="border-color: rgba(255,255,255,0.3); color: white; border-radius: 8px; text-transform: none; padding: 0 32px; backdrop-filter: blur(10px);" height="56" @click="$router.push('/contact')">
                Contact Us
              </v-btn>
            </div>
          </v-col>
          
          <v-col cols="12" lg="6" class="d-none d-lg-block position-relative" style="height: 600px;">
            <!-- Floating Mockups 3D Scene -->
            <div style="position: absolute; width: 100%; height: 100%; perspective: 1000px; transform-style: preserve-3d;">
              <!-- Main Center Phone -->
              <div style="position: absolute; top: 10%; left: 30%; width: 280px; height: 580px; background: rgba(10, 15, 40, 0.8); border: 2px solid rgba(0, 229, 255, 0.3); border-radius: 30px; box-shadow: 0 30px 60px rgba(0,0,0,0.8), 0 0 40px rgba(0,229,255,0.2); transform: rotateY(-15deg) rotateX(10deg); overflow: hidden; backdrop-filter: blur(10px);">
                <div style="padding: 20px; border-bottom: 1px solid rgba(255,255,255,0.1); display: flex; align-items: center;">
                  <div style="width: 40px; height: 40px; border-radius: 50%; background: linear-gradient(45deg, #7C4DFF, #00E5FF);"></div>
                  <div style="margin-left: 15px;">
                    <div style="width: 100px; height: 10px; background: rgba(255,255,255,0.2); border-radius: 5px; margin-bottom: 8px;"></div>
                    <div style="width: 60px; height: 8px; background: rgba(255,255,255,0.1); border-radius: 4px;"></div>
                  </div>
                </div>
                <!-- Analytics Chart -->
                <div style="padding: 20px;">
                  <svg width="100%" height="100" viewBox="0 0 200 100">
                    <path d="M0,80 Q40,40 80,60 T160,20 T200,40" fill="none" stroke="#00E5FF" stroke-width="4" style="filter: drop-shadow(0 0 8px #00E5FF);" />
                    <path d="M0,80 Q40,40 80,60 T160,20 T200,40 L200,100 L0,100 Z" fill="url(#grad)" opacity="0.2" />
                    <defs>
                      <linearGradient id="grad" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stop-color="#00E5FF" />
                        <stop offset="100%" stop-color="transparent" />
                      </linearGradient>
                    </defs>
                  </svg>
                </div>
                <div style="padding: 0 20px;">
                  <div style="width: 100%; height: 60px; background: rgba(255,255,255,0.05); border-radius: 12px; margin-bottom: 15px;"></div>
                  <div style="width: 100%; height: 60px; background: rgba(255,255,255,0.05); border-radius: 12px; margin-bottom: 15px;"></div>
                  <div style="width: 100%; height: 60px; background: rgba(255,255,255,0.05); border-radius: 12px;"></div>
                </div>
              </div>
              
              <!-- Floating Hologram Card 1 -->
              <div style="position: absolute; top: 30%; right: 0; width: 200px; background: rgba(124, 77, 255, 0.1); border: 1px solid rgba(124, 77, 255, 0.4); border-radius: 16px; padding: 20px; backdrop-filter: blur(10px); transform: translateZ(50px) rotateY(-25deg); box-shadow: 0 20px 40px rgba(0,0,0,0.5);">
                <v-icon icon="mdi-chart-bell-curve-cumulative" color="#7C4DFF" size="32" class="mb-3"></v-icon>
                <div style="font-size: 24px; font-weight: bold; color: white;">98.9%</div>
                <div style="font-size: 12px; color: rgba(255,255,255,0.6);">System Efficiency</div>
              </div>
              
              <!-- Floating Code Snippet -->
              <div style="position: absolute; bottom: 15%; left: 10%; width: 220px; background: rgba(0, 0, 0, 0.6); border: 1px solid rgba(0, 229, 255, 0.2); border-radius: 12px; padding: 15px; font-family: monospace; font-size: 12px; color: #00E5FF; transform: translateZ(80px); backdrop-filter: blur(10px);">
                <div><span style="color:#7C4DFF">const</span> core = <span style="color:#FFF">new</span> System()</div>
                <div style="padding-left: 10px; color: rgba(255,255,255,0.7);">await core.initialize()</div>
                <div style="padding-left: 10px;">core.deploy()</div>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <section class="py-24" style="background: #0B0F19;">
      <v-container style="max-width:1200px">
        <v-row align="center">
          <v-col cols="12" md="6">
            <h2 class="text-h3 font-weight-bold text-white mb-6">About Mirrorwebs<br><span class="text-primary">Architecting the Digital Future</span></h2>
            <p class="text-grey mb-4 text-h6 font-weight-light" style="line-height: 1.8;">
              At Mirrorwebs, we are not just a technology company; we are architects of digital transformation. Born from a passion for innovation, we have evolved into a powerhouse of creativity and engineering excellence, dedicated to solving the most complex business challenges.
            </p>
            <p class="text-grey mb-6" style="line-height: 1.8;">
              Our philosophy is simple: Technology must serve a purpose. Whether it's streamlining government operations with robust ERPs, enhancing public safety with AI-driven surveillance, or empowering startups with scalable mobile apps, every solution we build is designed to deliver measurable impact.
            </p>
            <p class="text-grey mb-8" style="line-height: 1.8;">
              We pride ourselves on a culture of continuous learning and agility. Our team of seasoned developers, visionary designers, and strategic consultants work in perfect synergy to turn your boldest ideas into reality.
            </p>
            <div class="d-flex gap-8 mb-8">
              <div>
                <div class="text-h4 text-primary font-weight-bold mb-1">Proven Track Record</div>
                <div class="text-grey">Delivering excellence consistently</div>
              </div>
              <div>
                <div class="text-h4 text-secondary font-weight-bold mb-1">Expert Team</div>
                <div class="text-grey">Skilled professionals at your service</div>
              </div>
            </div>
            <v-btn color="primary" variant="outlined" size="large" @click="$router.push('/discover')">Discover Our Story</v-btn>
          </v-col>
          <v-col cols="12" md="6">
            <div class="d-flex flex-column gap-4">
              <div class="glass-card pa-8" style="border: 1px solid rgba(0,229,255,0.2);">
                <div class="text-h5 text-white mb-2"><v-icon icon="mdi-account-group" color="primary" class="mr-2"></v-icon> Our Team Collaborating</div>
              </div>
              <div class="glass-card pa-8" style="border: 1px solid rgba(124,77,255,0.2);">
                <div class="text-h5 text-white mb-2"><v-icon icon="mdi-office-building" color="secondary" class="mr-2"></v-icon> Modern Office</div>
              </div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <section class="py-24 position-relative" style="background: #07091A;">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <h2 class="text-h3 font-weight-bold text-white mb-4">Featured Projects</h2>
          <p class="text-grey text-h6 font-weight-light">Explore some of our successful projects that have transformed businesses.</p>
        </div>
        
        <v-row>
          <v-col v-for="(p, i) in projects" :key="i" cols="12" md="4">
            <v-card class="glass-card h-100" color="transparent" elevation="0" style="border: 1px solid rgba(255,255,255,0.05);">
              <v-card-text class="pa-6">
                <div class="text-overline text-primary mb-2">{{ p.category }}</div>
                <h3 class="text-h5 text-white mb-3 font-weight-bold">{{ p.title }}</h3>
                <p class="text-grey mb-6">{{ p.desc }}</p>
                <v-btn variant="text" color="primary" class="px-0">Read Case Study <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon></v-btn>
              </v-card-text>
            </v-card>
          </v-col>
        </v-row>
        
        <div class="text-center mt-12">
          <v-btn color="primary" variant="outlined" size="large" @click="$router.push('/portfolio')">View All Projects</v-btn>
        </div>
      </v-container>
    </section>

    <section class="py-24 text-center position-relative" style="background: linear-gradient(180deg, #07091A 0%, #0A1128 100%);">
      <v-container style="max-width:800px; position:relative; z-index:5;">
        <h2 class="text-h2 font-weight-bold text-white mb-6">Ready to Transform Your Business?</h2>
        <p class="text-h6 text-grey font-weight-light mb-10">Let's discuss how Mirrorwebs can help you achieve your digital goals with our expert solutions.</p>
        <v-btn size="x-large" color="primary" class="px-10" @click="$router.push('/contact')">Get in Touch</v-btn>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const projects = [
  { title: 'Fleet Management ERP', category: 'Government', desc: 'Comprehensive fleet management system for tracking, maintenance, and dispatch of police vehicles.' },
  { title: 'Enterprise HRMS', category: 'Enterprise', desc: 'A comprehensive Human Resource Management System designed for modern organizations to manage the entire employee lifecycle.' },
  { title: 'Auto Fuel Dispensing', category: 'IoT Solutions', desc: 'Automated fuel dispensing system integrated with fleet cards for transparent fuel management.' },
  { title: 'ANPR System', category: 'AI & Surveillance', desc: 'Automatic Number Plate Recognition system for vehicle access control in gated communities and corporate offices.' },
  { title: 'Construction ERP', category: 'Government', desc: 'End-to-end construction management ERP for monitoring housing projects, inventory, and finances.' },
  { title: 'Legal Management System', category: 'Enterprise', desc: 'Digital platform for managing legal cases, documentation, and court proceedings.' }
]
</script>"""

pages["IndustriesPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <h1 class="section-title glow-text mb-4" style="font-size:clamp(2.5rem, 5vw, 4rem)">Industries We Transform</h1>
        <p class="section-subtitle mw-700 mx-auto">Delivering specialized digital solutions tailored to the unique challenges and opportunities of diverse sectors.</p>
      </v-container>
    </section>
    
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col v-for="i in industries" :key="i.name" cols="12" md="6">
            <div class="glass-card pa-8 h-100 d-flex flex-column" style="border: 1px solid rgba(255,255,255,0.05); transition: transform 0.3s; cursor: pointer;">
              <h3 class="text-white text-h5 font-weight-bold mb-4">{{ i.name }}</h3>
              <p class="text-grey mb-6 flex-grow-1">{{ i.desc }}</p>
              <div class="d-flex flex-wrap gap-2 mb-6">
                <v-chip v-for="tag in i.tags" :key="tag" color="primary" variant="outlined" size="small">{{ tag }}</v-chip>
              </div>
              <div><v-btn variant="text" color="primary" class="px-0">Discuss Your Project <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon></v-btn></div>
            </div>
          </v-col>
        </v-row>
        
        <div class="glass-card mt-16 pa-12 text-center" style="background: rgba(0, 229, 255, 0.03); border: 1px solid rgba(0, 229, 255, 0.2);">
          <h3 class="text-h4 text-white font-weight-bold mb-4">Don't See Your Industry?</h3>
          <p class="text-grey text-h6 font-weight-light mb-8 mw-700 mx-auto">Our expertise spans across various domains. We build custom solutions adapted to any business model or sector.</p>
          <v-btn size="x-large" color="primary" @click="$router.push('/contact')">Let's Talk Innovation</v-btn>
        </div>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const industries = [
  { name: 'Government & Public Sector', desc: 'Enhancing transparency and efficiency in governance with secure, scalable digital platforms for citizen services and administration.', tags: ['E-Governance Portals', 'Smart City Solutions', 'Public Safety Systems'] },
  { name: 'FinTech & Banking', desc: 'Powering the future of finance with secure core banking systems, payment gateways, and blockchain-enabled transaction layers.', tags: ['Core Banking Systems', 'Digital Wallets', 'Fraud Detection AI'] },
  { name: 'Healthcare & Life Sciences', desc: 'Revolutionizing patient care through telemedicine, electronic health records, and AI-driven diagnostic assistance tools.', tags: ['Telemedicine Apps', 'EHR/EMR Systems', 'Health Analytics'] },
  { name: 'Retail & E-Commerce', desc: 'Creating seamless omnichannel shopping experiences with robust e-commerce engines and smart inventory management.', tags: ['Omnichannel Platforms', 'Inventory Management', 'Customer Loyalty Apps'] },
  { name: 'Real Estate & Construction', desc: 'Digitizing the built world with construction ERPs, smart building management, and virtual property tour platforms.', tags: ['Construction ERP', 'Smart Home IoT', 'Property Management'] },
  { name: 'Logistics & Supply Chain', desc: 'Optimizing fleet operations and supply chains with real-time tracking, route optimization, and automated warehouse management.', tags: ['Fleet Management', 'Supply Chain Analytics', 'Last-Mile Delivery'] },
  { name: 'Legal & Corporate', desc: 'Streamlining legal workflows and corporate governance with document automation, case management, and compliance tools.', tags: ['Legal Case Management', 'Contract Automation', 'Corporate Compliance'] },
  { name: 'Education & EdTech', desc: 'Transforming learning with interactive LMS platforms, virtual classrooms, and personalized student engagement systems.', tags: ['Learning Management', 'Virtual Classrooms', 'Student Analytics'] },
  { name: 'Manufacturing & Industry 4.0', desc: 'Driving operational excellence with IoT sensors, predictive maintenance, and smart factory automation solutions.', tags: ['Industrial IoT', 'Predictive Maintenance', 'Smart Factory'] }
]
</script>"""

pages["ServicesPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <h1 class="section-title glow-text mb-4">Our Services</h1>
        <p class="section-subtitle mw-700 mx-auto">Comprehensive digital solutions designed to accelerate your business growth and innovation.</p>
      </v-container>
    </section>
    
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col v-for="s in services" :key="s.title" cols="12" md="6" lg="4">
            <div class="glass-card pa-8 h-100 d-flex flex-column">
              <h3 class="text-white text-h5 font-weight-bold mb-4">{{ s.title }}</h3>
              <p class="text-grey mb-6 flex-grow-1">{{ s.desc }}</p>
              <div class="d-flex flex-wrap gap-2 mb-6">
                <v-chip v-for="tag in s.tags" :key="tag" color="secondary" variant="outlined" size="small">{{ tag }}</v-chip>
              </div>
              <div><v-btn variant="text" color="primary" class="px-0">Get a Quote <v-icon icon="mdi-arrow-right" class="ml-2"></v-icon></v-btn></div>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
    
    <section class="py-24" style="background: rgba(0,0,0,0.3);">
      <v-container style="max-width:1200px">
        <div class="text-center mb-16">
          <h2 class="text-h3 font-weight-bold text-white mb-4">How We Work</h2>
          <p class="text-grey text-h6 font-weight-light">Our proven methodology ensures successful project delivery every time.</p>
        </div>
        
        <v-row>
          <v-col cols="12" sm="6" lg="3" v-for="step in steps" :key="step.num">
            <div class="text-center">
              <div class="text-h2 font-weight-black text-primary mb-4" style="opacity: 0.3;">{{ step.num }}</div>
              <h4 class="text-h5 text-white font-weight-bold mb-3">{{ step.title }}</h4>
              <p class="text-grey">{{ step.desc }}</p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const services = [
  { title: 'Web Development', desc: 'Custom web applications built with modern technologies like Vue.js, React, and Node.js for scalability and performance.', tags: ['SPA & PWA Development', 'E-commerce Solutions', 'CMS Development'] },
  { title: 'Mobile Development', desc: 'Native and cross-platform mobile apps that deliver exceptional user experiences on iOS and Android devices.', tags: ['iOS & Android Apps', 'Flutter & React Native', 'Enterprise Mobility'] },
  { title: 'Product Development', desc: 'End-to-end product engineering from ideation and prototyping to full-scale development and launch.', tags: ['MVP Development', 'SaaS Products', 'Product Modernization'] },
  { title: 'Software Testing', desc: 'Ensuring flawless performance with comprehensive automated and manual testing strategies.', tags: ['Automated Testing', 'Performance Testing', 'Security Testing'] },
  { title: 'Managed Services', desc: 'Proactive IT infrastructure management and support to ensure your business operations never stop.', tags: ['24/7 Support', 'Infrastructure Management', 'Cloud Maintenance'] },
  { title: 'Cognitive Technologies', desc: 'Leveraging Artificial Intelligence and Machine Learning to automate processes and drive intelligent decisions.', tags: ['Machine Learning', 'Natural Language Processing', 'Computer Vision'] },
  { title: 'Internet of Things', desc: 'Connecting devices, sensors, and data to create smart ecosystems that improve efficiency and control.', tags: ['Industrial IoT', 'Smart Home Solutions', 'IoT Analytics'] },
  { title: 'Embedded Systems', desc: 'Designing and developing reliable embedded software and firmware for specialized hardware applications.', tags: ['Firmware Development', 'RTOS', 'Microcontroller Programming'] },
  { title: 'Cloud Computing', desc: 'Scalable cloud solutions including migration, architecture design, and serverless computing.', tags: ['AWS/Azure/GCP', 'Cloud Migration', 'Serverless Architecture'] },
  { title: 'UI/UX Design', desc: 'Crafting intuitive and engaging user interfaces that provide seamless digital experiences.', tags: ['User Research', 'Wireframing & Prototyping', 'Visual Design'] },
  { title: 'Cyber Security', desc: 'Protecting your digital assets with advanced security assessments, penetration testing, and compliance audits.', tags: ['Vulnerability Assessment', 'Penetration Testing', 'Security Audits'] },
  { title: 'Data Analytics', desc: 'Transforming raw data into actionable insights with advanced analytics and visualization tools.', tags: ['Big Data Analytics', 'Business Intelligence', 'Predictive Modeling'] }
]
const steps = [
  { num: '1', title: 'Discovery', desc: 'We analyze your requirements and business goals.' },
  { num: '2', title: 'Design', desc: 'We create intuitive designs and architectural plans.' },
  { num: '3', title: 'Development', desc: 'We build your solution using agile methodologies.' },
  { num: '4', title: 'Delivery', desc: 'We deploy, test, and support your application.' }
]
</script>"""

pages["TechnologiesPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <h1 class="section-title glow-text mb-4">Our Tech Stack</h1>
        <p class="section-subtitle mw-700 mx-auto">We leverage the latest frameworks and tools to build scalable, secure, and high-performance solutions.</p>
      </v-container>
    </section>
    
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row>
          <v-col cols="12" md="6" v-for="t in tech" :key="t.cat">
            <div class="glass-card pa-10 h-100">
              <h3 class="text-h5 text-white font-weight-bold mb-8" style="border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 16px;">{{ t.cat }}</h3>
              <v-row>
                <v-col cols="6" sm="4" v-for="i in t.items" :key="i" class="text-center mb-4">
                  <div class="pa-4" style="background: rgba(255,255,255,0.03); border-radius: 12px; border: 1px solid rgba(255,255,255,0.05);">
                    <div class="text-white font-weight-medium">{{ i }}</div>
                  </div>
                </v-col>
              </v-row>
            </div>
          </v-col>
        </v-row>
        
        <div class="glass-card mt-16 pa-12 text-center" style="background: rgba(124, 77, 255, 0.05); border: 1px solid rgba(124, 77, 255, 0.2);">
          <h3 class="text-h4 text-white font-weight-bold mb-4">Need a Specific Technology?</h3>
          <p class="text-grey text-h6 font-weight-light mb-8 mw-700 mx-auto">Our team is adaptable and continuously learning. We can integrate with your existing stack or recommend the best tools for your project.</p>
          <v-btn size="x-large" color="secondary" @click="$router.push('/contact')">Consult Our Experts</v-btn>
        </div>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const tech = [
  { cat: 'Frontend & Mobile', items: ['Vue.js', 'React', 'Angular', 'Flutter', 'TypeScript'] },
  { cat: 'Backend & API', items: ['Node.js', 'Python', 'Java', 'Go', 'GraphQL'] },
  { cat: 'Cloud & DevOps', items: ['AWS', 'Google Cloud', 'Docker', 'Kubernetes'] },
  { cat: 'Data & AI', items: ['MongoDB', 'PostgreSQL', 'Redis', 'TensorFlow'] }
]
</script>"""

pages["DiscoverPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <h1 class="section-title glow-text mb-4">Discover Mirrorwebs</h1>
        <p class="section-subtitle mw-700 mx-auto">We are a team of innovators, creators, and problem solvers dedicated to shaping the future of technology.</p>
      </v-container>
    </section>
    
    <section class="py-20">
      <v-container style="max-width:900px">
        <div class="mb-16">
          <h2 class="text-h3 font-weight-bold text-white mb-6">About Us</h2>
          <p class="text-h6 text-grey font-weight-light mb-6" style="line-height: 1.8;">
            Mirrorwebs is more than just a software development company; we are a collective of passionate technologists, creative thinkers, and strategic problem solvers. Headquartered in Hyderabad, India, we have established ourselves as a trusted partner for businesses seeking to navigate the complexities of the digital age.
          </p>
          <p class="text-h6 text-grey font-weight-light mb-6" style="line-height: 1.8;">
            Our journey began with a simple yet powerful idea: to democratize access to cutting-edge technology. We recognized that while technology was advancing at breakneck speed, many businesses struggled to keep up. We set out to bridge this gap by providing accessible, scalable, and high-impact digital solutions.
          </p>
          <p class="text-h6 text-grey font-weight-light" style="line-height: 1.8;">
            Today, we are proud to serve a diverse portfolio of clients, ranging from government agencies and large enterprises to dynamic startups. Our success is built on a foundation of technical excellence, deep industry knowledge, and an unwavering commitment to client satisfaction.
          </p>
        </div>
        
        <div class="mb-16">
          <h2 class="text-h3 font-weight-bold text-white mb-6">Our Culture</h2>
          <p class="text-h6 text-grey font-weight-light mb-6" style="line-height: 1.8;">
            At Mirrorwebs, we believe that great software is built by great people. We have cultivated a culture of continuous learning, collaboration, and innovation. We encourage our team members to challenge the status quo, experiment with new ideas, and take ownership of their work.
          </p>
          <p class="text-h6 text-grey font-weight-light" style="line-height: 1.8;">
            We foster an inclusive environment where diversity is celebrated and every voice is heard. We believe that diverse perspectives lead to better solutions and a more vibrant workplace. Our team is our greatest asset, and we invest heavily in their professional growth and well-being.
          </p>
        </div>

        <v-row class="mb-16">
          <v-col cols="12" md="6">
            <div class="glass-card pa-8 h-100" style="background: rgba(0,229,255,0.05);">
              <h3 class="text-h4 font-weight-bold text-primary mb-4">Our Vision</h3>
              <p class="text-grey text-h6 font-weight-light">To be the global catalyst for digital innovation, creating a future where businesses of all sizes can harness the full potential of technology to solve humanity's most pressing challenges.</p>
            </div>
          </v-col>
          <v-col cols="12" md="6">
            <div class="glass-card pa-8 h-100" style="background: rgba(124,77,255,0.05);">
              <h3 class="text-h4 font-weight-bold text-secondary mb-4">Our Mission</h3>
              <p class="text-grey text-h6 font-weight-light">To empower organizations with robust, scalable, and intuitive digital solutions. We are committed to delivering excellence through agile methodologies, continuous learning, and a customer-centric approach.</p>
            </div>
          </v-col>
        </v-row>

        <div class="mb-16">
          <h2 class="text-h3 font-weight-bold text-white mb-8 text-center">Our Core Values</h2>
          <p class="text-center text-grey mb-12">The principles that guide our decisions and define our culture.</p>
          <v-row>
            <v-col cols="12" sm="6" v-for="v in values" :key="v.title">
              <div class="glass-card pa-6 d-flex align-center gap-4">
                <v-icon :icon="v.icon" color="primary" size="40"></v-icon>
                <div>
                  <div class="text-h6 text-white font-weight-bold">{{ v.title }}</div>
                  <div class="text-grey">{{ v.desc }}</div>
                </div>
              </div>
            </v-col>
          </v-row>
        </div>

        <div class="glass-card pa-12 text-center" style="background: rgba(255,255,255,0.02);">
          <h3 class="text-h4 text-white font-weight-bold mb-4">Join Our Journey</h3>
          <p class="text-grey text-h6 font-weight-light mb-8">We are always looking for passionate individuals to join our growing team. If you love technology and innovation, we'd love to hear from you.</p>
          <v-btn size="x-large" color="primary" @click="$router.push('/contact')">Work With Us</v-btn>
        </div>

      </v-container>
    </section>
  </div>
</template>
<script setup>
const values = [
  { title: 'Innovation', desc: 'We constantly push boundaries to find new and better ways to solve problems.', icon: 'mdi-lightbulb-on' },
  { title: 'Integrity', desc: 'We believe in transparency, honesty, and ethical business practices.', icon: 'mdi-shield-check' },
  { title: 'Collaboration', desc: 'We work together with our clients as one team to achieve shared goals.', icon: 'mdi-handshake' },
  { title: 'Excellence', desc: 'We are committed to delivering the highest quality in everything we do.', icon: 'mdi-star' }
]
</script>"""

pages["ClientsPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <h1 class="section-title glow-text mb-4">Our Clients</h1>
        <p class="section-subtitle mw-700 mx-auto">Trusted by leading government and corporate entities</p>
      </v-container>
    </section>
    
    <section class="py-20">
      <v-container style="max-width:1200px">
        <h2 class="text-h4 text-white mb-8 font-weight-bold text-center">Government Sector</h2>
        <v-row class="mb-16" justify="center">
          <v-col cols="12" md="4" v-for="c in govClients" :key="c">
            <div class="glass-card pa-8 text-center d-flex flex-column justify-center align-center h-100" style="min-height: 150px;">
              <v-icon icon="mdi-bank" size="48" color="primary" class="mb-4"></v-icon>
              <h3 class="text-h6 text-white font-weight-bold">{{ c }}</h3>
            </div>
          </v-col>
        </v-row>

        <h2 class="text-h4 text-white mb-8 font-weight-bold text-center">Corporate Partners</h2>
        <v-row justify="center">
          <v-col cols="12" md="4" v-for="c in corpClients" :key="c">
            <div class="glass-card pa-8 text-center d-flex flex-column justify-center align-center h-100" style="min-height: 150px;">
              <v-icon icon="mdi-domain" size="48" color="secondary" class="mb-4"></v-icon>
              <h3 class="text-h6 text-white font-weight-bold">{{ c }}</h3>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const govClients = ['Telangana State Police', 'Telangana State Police Housing Corporation', 'Rajasthan State PHED']
const corpClients = ['Ramky Group', 'iDream Media']
</script>"""

pages["PortfolioPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <h1 class="section-title glow-text mb-4">Our Portfolio</h1>
        <p class="section-subtitle mw-700 mx-auto">Showcasing our success stories across Government and Enterprise sectors</p>
      </v-container>
    </section>
    
    <section class="py-20">
      <v-container style="max-width:1200px">
        <h2 class="text-h3 font-weight-bold text-white mb-10 text-center">Government Projects</h2>
        <v-row class="mb-16">
          <v-col cols="12" md="6" v-for="p in govProjects" :key="p.title">
            <div class="glass-card pa-8 h-100">
              <div class="text-overline text-primary mb-2">{{ p.category }}</div>
              <h3 class="text-h5 text-white font-weight-bold mb-2">{{ p.title }}</h3>
              <div class="text-secondary font-weight-medium mb-4">{{ p.client }}</div>
              <p class="text-grey mb-0">{{ p.desc }}</p>
            </div>
          </v-col>
        </v-row>

        <h2 class="text-h3 font-weight-bold text-white mb-10 text-center mt-16">Other Success Stories</h2>
        <v-row>
          <v-col cols="12" md="6" lg="4" v-for="p in otherProjects" :key="p.title">
            <div class="glass-card pa-8 h-100">
              <div class="text-overline text-primary mb-2">{{ p.category }}</div>
              <h3 class="text-h5 text-white font-weight-bold mb-4">{{ p.title }}</h3>
              <p class="text-grey mb-0">{{ p.desc }}</p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>
  </div>
</template>
<script setup>
const govProjects = [
  { title: 'Fleet Management ERP', category: 'Government', client: 'Telangana State Police', desc: 'Comprehensive fleet management system for tracking, maintenance, and dispatch of police vehicles.' },
  { title: 'Auto Fuel Dispensing', category: 'IoT Solutions', client: 'Telangana State Police', desc: 'Automated fuel dispensing system integrated with fleet cards for transparent fuel management.' },
  { title: 'Construction ERP', category: 'Government', client: 'TS Police Housing Corp', desc: 'End-to-end construction management ERP for monitoring housing projects, inventory, and finances.' },
  { title: 'Legal Management System', category: 'Enterprise', client: 'TS Police Housing Corp', desc: 'Digital platform for managing legal cases, documentation, and court proceedings.' },
  { title: 'E-Office Solution', category: 'Enterprise', client: 'TS Police Housing Corp', desc: 'Paperless office solution for file tracking, approvals, and inter-departmental communication.' }
]
const otherProjects = [
  { title: 'Enterprise HRMS', category: 'Enterprise', desc: 'A comprehensive Human Resource Management System designed for modern organizations to manage the entire employee lifecycle.' },
  { title: 'ANPR System', category: 'AI & Surveillance', desc: 'Automatic Number Plate Recognition system for vehicle access control in gated communities and corporate offices.' },
  { title: 'E-Commerce Platform', category: 'Web Development', desc: 'A full-featured e-commerce solution with real-time inventory management.' },
  { title: 'Smart Home App', category: 'Mobile Development', desc: 'IoT enabled mobile application for controlling smart home devices.' },
  { title: 'Core Banking Solution', category: 'FinTech', desc: 'A modern Core Banking System (CBS) for financial institutions.' },
  { title: 'Health Tracker', category: 'Product Development', desc: 'Wearable integration and health data analysis platform.' }
]
</script>"""

pages["ContactPage.vue"] = """<template>
  <div>
    <section class="page-hero">
      <div class="page-hero-bg"></div>
      <div class="page-hero-grid"></div>
      <v-container style="max-width:1200px;position:relative;z-index:5" class="py-16 text-center">
        <h1 class="section-title glow-text mb-4">Contact Us</h1>
        <p class="section-subtitle mw-700 mx-auto">We'd love to hear from you. Let's start a conversation.</p>
      </v-container>
    </section>
    
    <section class="py-20">
      <v-container style="max-width:1200px">
        <v-row class="gap-row">
          <v-col cols="12" lg="5">
            <h2 class="text-h3 font-weight-bold text-white mb-6">Get In Touch</h2>
            <p class="text-grey mb-10 text-h6 font-weight-light">Have a project in mind or just want to say hi? Our team is ready to answer all your questions.</p>
            
            <div class="d-flex align-start gap-4 mb-8">
              <v-icon icon="mdi-map-marker" color="primary" size="36" class="mt-1"></v-icon>
              <div>
                <div class="text-h6 text-white font-weight-bold mb-2">Visit Us</div>
                <div class="text-grey" style="line-height: 1.6;">H.no.3-127/39/2, Manikanta Nagar,<br>Boduppal, Hyderabad, Telangana,<br>India, 500092</div>
              </div>
            </div>
            
            <div class="d-flex align-start gap-4 mb-8">
              <v-icon icon="mdi-email" color="primary" size="36" class="mt-1"></v-icon>
              <div>
                <div class="text-h6 text-white font-weight-bold mb-2">Email Us</div>
                <div class="text-grey">mirrorwebs@gmail.com</div>
              </div>
            </div>

            <div class="d-flex align-start gap-4">
              <v-icon icon="mdi-phone" color="primary" size="36" class="mt-1"></v-icon>
              <div>
                <div class="text-h6 text-white font-weight-bold mb-2">Call Us</div>
                <div class="text-grey">+91 8977111142</div>
              </div>
            </div>
          </v-col>
          
          <v-col cols="12" lg="7">
            <div class="glass-card pa-8 pa-md-12">
              <h3 class="text-h5 text-white font-weight-bold mb-8">Send us a Message</h3>
              <v-form @submit.prevent="submitForm">
                <v-row>
                  <v-col cols="12" md="6">
                    <v-text-field label="First Name" placeholder="John" variant="outlined" bg-color="rgba(255,255,255,0.03)" color="primary"></v-text-field>
                  </v-col>
                  <v-col cols="12" md="6">
                    <v-text-field label="Last Name" placeholder="Doe" variant="outlined" bg-color="rgba(255,255,255,0.03)" color="primary"></v-text-field>
                  </v-col>
                  <v-col cols="12">
                    <v-text-field label="Email Address" placeholder="john@example.com" variant="outlined" bg-color="rgba(255,255,255,0.03)" color="primary"></v-text-field>
                  </v-col>
                  <v-col cols="12">
                    <v-text-field label="Subject" placeholder="General Inquiry" variant="outlined" bg-color="rgba(255,255,255,0.03)" color="primary"></v-text-field>
                  </v-col>
                  <v-col cols="12">
                    <v-textarea label="Message" placeholder="Tell us about your project..." rows="4" variant="outlined" bg-color="rgba(255,255,255,0.03)" color="primary"></v-textarea>
                  </v-col>
                  <v-col cols="12">
                    <v-btn block size="x-large" color="primary" class="font-weight-bold text-black mt-4">Send Message</v-btn>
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
const submitForm = () => {
  alert('Message sent successfully!')
}
</script>"""

for filename, content in pages.items():
    with open(f"src/pages/{filename}", "w") as f:
        f.write(content)

