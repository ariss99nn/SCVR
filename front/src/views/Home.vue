<template>
  <div class="text-center mt-5">
    <h1>Bienvenido a MiApp</h1>
    <p class="lead">Esta aplicación te permite sacar citas con veterinarios de forma fácil y rápida.</p>

    <!-- Mostrar botones solo si NO está logueado -->
    <router-link
      v-if="!isLoggedIn"
      to="/registro"
      class="btn btn-primary me-2"
    >
      Registrarse
    </router-link>
    <router-link
      v-if="!isLoggedIn"
      to="/login"
      class="btn btn-secondary"
    >
      Iniciar sesión
    </router-link>

    <!-- Mostrar botón de citas solo si está logueado -->
    <router-link
      v-if="isLoggedIn"
      to="/citas"
      class="btn btn-success mt-3"
    >
      Ver mis Citas
    </router-link>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useAuthStore } from '../store/authstore.js'

const authStore = useAuthStore()

const isLoggedIn = computed(() => !!authStore.accessToken)

onMounted(() => {
  authStore.loadFromStorage() // Carga el token del localStorage (si existe)
})
</script>
