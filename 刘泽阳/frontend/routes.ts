import type { RouteRecordRaw } from 'vue-router'
import ModuleHome from './ModuleHome.vue'

const routes: RouteRecordRaw[] = [
  { path: '/housekeeping', name: 'housekeeping', component: ModuleHome },
]

export default routes
