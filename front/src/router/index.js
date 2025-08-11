import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../store/authstore.js'

// Importa las vistas principales:
import Home from '../views/Home.vue'

// Importa las vistas modulares:
import Login from '../modules/usuarios/views/Login.vue'
import Registro from '../modules/usuarios/views/Registro.vue'
import Perfil from '../modules/usuarios/views/Perfil.vue'
import Usuarios from '../modules/usuarios/views/Usuarios.vue'

import Animales from '../modules/animales/views/Animales.vue'
import Veterinarios from '../modules/veterinario/views/Veterinarios.vue'
import Citas from '../modules/citas/views/Citas.vue'

const routes = [
  { path: '/', component: Home },

  { path: '/animales', component: Animales, meta: { requiresAuth: true } },
  { path: '/veterinarios', component: Veterinarios },
  { path: '/citas', component: Citas, meta: { requiresAuth: true } },

  // Vistas modulares
  { path: '/login', component: Login, meta: { guest: true } },
  { path: '/registro', component: Registro, meta: { guest: true } },
  { path: '/perfil', component: Perfil, meta: { requiresAuth: true } },
  { path: '/usuarios', component: Usuarios, meta: { requiresAuth: true, requiresAdmin: true } },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const auth = useAuthStore()
  if (!auth.isAuthenticated) auth.loadFromStorage()

  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    next('/login')
  } else if (to.meta.guest && auth.isAuthenticated) {
    next('/') // si es guest y está logueado, redirige a perfil
  } else if (to.meta.requiresAdmin && !auth.isAdmin) {
    next('/')
  } else {
    next()
  }
})

export default router
