<template>
  <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
    <div class="container">
      <router-link to="/" class="navbar-brand">Veterinario Rural</router-link>

      <button
        class="navbar-toggler"
        type="button"
        data-bs-toggle="collapse"
        data-bs-target="#navbarNav"
        aria-controls="navbarNav"
        aria-expanded="false"
        aria-label="Toggle navigation"
      >
        <span class="navbar-toggler-icon"></span>
      </button>

      
      <div class="collapse navbar-collapse" id="navbarNav">
        <ul class="navbar-nav ms-auto">
          <li class="nav-item">
            <router-link to="/" class="nav-link">Home</router-link>
          </li>

          <!-- ruta de animales -->
          <li class="nav-item">
            <router-link to="/animales" class="nav-link">Animales</router-link>
          </li>

          <!-- ruta de veterinarios -->

          <li class="nav-item">
            <router-link to="/veterinarios" class="nav-link">Veterinarios</router-link>
          </li>
          <li class="nav-item" v-if="isLoggedIn">
            <router-link to="/citas" class="nav-link">Citas</router-link>
          </li>

          

          

          <li class="nav-item" v-if="isLoggedIn">
            <router-link to="/perfil" class="nav-link">Perfil</router-link>
          </li>
          <li class="nav-item" v-if="isLoggedIn">
            <router-link to="/usuarios" class="nav-link">Usuarios</router-link>
          </li>

          <li class="nav-item" v-if="isLoggedIn">
            <a href="#" class="nav-link" @click.prevent="logout">Cerrar sesión</a>
          </li>
        </ul>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { computed } from 'vue'
import { useAuthStore } from '../store/authstore.js'
import { useRouter } from 'vue-router'

const auth = useAuthStore()
const router = useRouter()

const isLoggedIn = computed(() => !!auth.user)

function logout() {
  auth.logout()
  router.push('/')
}
</script>
