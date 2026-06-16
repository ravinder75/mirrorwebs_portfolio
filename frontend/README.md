# Mirrorwebs — Official Website

> A modern, futuristic IT company website built with **Vue 3 + Vuetify 3 + Vue Router 4**  
> Dark cyber-tech theme · Glassmorphism UI · Fully responsive · 8 complete pages

---

## ⚡ Quick Start

### 1. Install dependencies
```bash
cd /media/mirrorwebs/Mirrorwebs1/mirrowebs
npm install
```

### 2. Start development server
```bash
npm run dev
```

Open in browser: **http://localhost:5173**

### 3. Build for production
```bash
npm run build
```

### 4. Preview production build
```bash
npm run preview
```

---

## 📁 Project Structure

```
mirrowebs/
├── index.html
├── package.json
├── vite.config.js
└── src/
    ├── main.js               # Vue app entry (Vuetify + Router setup)
    ├── App.vue               # Root layout: Navbar + Router View + Global CSS
    ├── router/
    │   └── index.js          # All 8 routes (hash-based)
    ├── components/
    │   └── SiteFooter.vue    # Shared footer (used on every page)
    └── pages/
        ├── HomePage.vue      # Hero · About · Projects · CTA
        ├── IndustriesPage.vue # 9 industry cards
        ├── ServicesPage.vue   # 12 services + How We Work
        ├── TechnologiesPage.vue # Tech stack grid
        ├── DiscoverPage.vue   # About · Culture · Vision · Values
        ├── ClientsPage.vue    # Government + Corporate clients
        ├── PortfolioPage.vue  # Project portfolio grid
        └── ContactPage.vue    # Contact form + info
```

---

## 🗺️ Pages & URLs

| Route | Page | Description |
|-------|------|-------------|
| `/#/` | Home | Hero, About, Featured Projects, CTA |
| `/#/industries` | Industries | 9 sector cards with features |
| `/#/services` | Services | 12 service cards + process steps |
| `/#/technologies` | Technologies | Tech stack by category |
| `/#/discover` | Discover | Company story, culture, values |
| `/#/clients` | Clients | Government + Corporate clients |
| `/#/portfolio` | Portfolio | Full project portfolio grid |
| `/#/contact` | Contact | Contact form + address/email/phone |

---

## 🎨 Design System

| Element | Value |
|---------|-------|
| Background | `#07091A` (dark navy) |
| Primary | `#00E5FF` (neon cyan) |
| Secondary | `#7C4DFF` (neon purple) |
| Font | Inter (Google Fonts) |
| Card Style | Glassmorphism (`backdrop-filter: blur`) |
| Animations | CSS `floatUpDown` + Canvas particle network |

---

## 🛠️ Tech Stack

- **Vue 3** (Composition API)
- **Vuetify 3** (Material Design components)
- **Vue Router 4** (Hash history, 8 routes)
- **Vite 4** (Build tool)
- **@mdi/font** (Material Design Icons)
- **Canvas API** (Particle network on homepage)

---

## 📞 Company Info (Mirrorwebs)

- **Address:** H.no.3-127/39/2, Manikanta Nagar, Boduppal, Hyderabad, Telangana, India, 500092
- **Email:** mirrorwebs@gmail.com
- **Phone:** +91 8977111142
- **LinkedIn:** [linkedin.com](https://linkedin.com)

---

## 📝 License

© 2026 Mirrorwebs Pvt Ltd. All rights reserved.
