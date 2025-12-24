import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import { 
  DashboardPage, 
  LoginPage, 
  SchemaListPage, 
  ContentListPage 
} from '@/pages'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: DashboardPage,
    },
    {
      path: '/login',
      name: 'login',
      component: LoginPage,
    },
    {
      path: '/schemas',
      name: 'schemas',
      component: SchemaListPage,
    },
    {
      path: '/contents',
      name: 'contents',
      component: ContentListPage,
    },
    {
      path: '/dashboard',
      redirect: '/'
    },
    {
      path: '/about',
      name: 'about',
      component: () => import('../views/AboutView.vue'),
    },
    {
      path: "/admin",
      name: "admin",
      component: () => import('@/views/AdminView.vue')
    }
  ],
})

export default router

export default router
