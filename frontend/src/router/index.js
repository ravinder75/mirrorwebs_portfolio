import { createRouter, createWebHashHistory } from 'vue-router'
import HomePage from '../pages/HomePage.vue'
import IndustriesPage from '../pages/IndustriesPage.vue'
import TechnologiesPage from '../pages/TechnologiesPage.vue'
import DiscoverPage from '../pages/DiscoverPage.vue'
import ClientsPage from '../pages/ClientsPage.vue'
import PortfolioPage from '../pages/PortfolioPage.vue'
import ContactPage from '../pages/ContactPage.vue'
import ProductsPage from '../pages/ProductsPage.vue'
import AnprProductPage from '../pages/products/AnprProductPage.vue'
import FaceRecognitionProductPage from '../pages/products/FaceRecognitionProductPage.vue'
import CrowdVehicleIntelligenceProductPage from '../pages/products/CrowdVehicleIntelligenceProductPage.vue'
import FuelStationSafetyProductPage from '../pages/products/FuelStationSafetyProductPage.vue'
import TrafficViolationProductPage from '../pages/products/TrafficViolationProductPage.vue'
import SmartAttendanceProductPage from '../pages/products/SmartAttendanceProductPage.vue'
import CollegeErpProductPage from '../pages/products/CollegeErpProductPage.vue'
import FleetManagementErpProductPage from '../pages/products/FleetManagementErpProductPage.vue'
import ConstructionErpProductPage from '../pages/products/ConstructionErpProductPage.vue'
import EnterpriseHrmsProductPage from '../pages/products/EnterpriseHrmsProductPage.vue'
import AutoFuelDispensingProductPage from '../pages/products/AutoFuelDispensingProductPage.vue'
import LegalManagementSystemProductPage from '../pages/products/LegalManagementSystemProductPage.vue'

const routes = [
  { path: '/', component: HomePage },
  { path: '/products', component: ProductsPage },
  { path: '/products/anpr', component: AnprProductPage },
  { path: '/products/face-recognition', component: FaceRecognitionProductPage },
  { path: '/products/crowd-vehicle-intelligence', component: CrowdVehicleIntelligenceProductPage },
  { path: '/products/fuel-station-safety', component: FuelStationSafetyProductPage },
  { path: '/products/traffic-violation-detection', component: TrafficViolationProductPage },
  { path: '/products/smart-attendance', component: SmartAttendanceProductPage },
  { path: '/products/college-erp', component: CollegeErpProductPage },
  { path: '/products/fleet-management-erp', component: FleetManagementErpProductPage },
  { path: '/products/construction-erp', component: ConstructionErpProductPage },
  { path: '/products/enterprise-hrms', component: EnterpriseHrmsProductPage },
  { path: '/products/auto-fuel-dispensing', component: AutoFuelDispensingProductPage },
  { path: '/products/legal-management-system', component: LegalManagementSystemProductPage },
  { path: '/industries', component: IndustriesPage },
  { path: '/technologies', component: TechnologiesPage },
  { path: '/discover', component: DiscoverPage },
  { path: '/clients', component: ClientsPage },
  { path: '/portfolio', component: PortfolioPage },
  { path: '/contact', component: ContactPage },
]

const router = createRouter({
  history: createWebHashHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 }
  }
})

export default router
