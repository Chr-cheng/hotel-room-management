import { createRouter, createWebHistory } from 'vue-router'
import basic_dataRoutes from '../modules/basic-data/routes'
import reservationRoutes from '../modules/reservation/routes'
import front_deskRoutes from '../modules/front-desk/routes'
import housekeepingRoutes from '../modules/housekeeping/routes'
import pricing_queryRoutes from '../modules/pricing-query/routes'
import statistics_complaintRoutes from '../modules/statistics-complaint/routes'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/basic-data' },
    ...basic_dataRoutes, ...reservationRoutes, ...front_deskRoutes, ...housekeepingRoutes, ...pricing_queryRoutes, ...statistics_complaintRoutes,
  ],
})

export default router
