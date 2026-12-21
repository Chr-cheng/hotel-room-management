import type { RouteRecordRaw } from 'vue-router'
import ModuleHome from './ModuleHome.vue'

const routes: RouteRecordRaw[] = [
  { path: '/reservation', name: 'reservation', component: ModuleHome },
]

export default routes
