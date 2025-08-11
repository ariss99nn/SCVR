<template>
  <div class="container mt-5">
    <h2>Lista de Usuarios</h2>
    <table class="table table-striped">
      <thead>
        <tr>
          <th>Usuario</th>
          <th>Nombre</th>
          <th>Apellido</th>
          <th>Email</th>
          <th>Rol</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="u in usuarios" :key="u.id">
          <td>{{ u.username }}</td>
          <td>{{ u.nombre }}</td>
          <td>{{ u.apellido }}</td>
          <td>{{ u.email }}</td>
          <td>{{ u.rol }}</td>
        </tr>
      </tbody>
    </table>

    <div v-if="error" class="alert alert-danger">{{ error }}</div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useUsuariosStore } from '../store/Usuario.js'

const auth = useUsuariosStore()
const usuarios = ref([])
const error = ref(null)

onMounted(async () => {
  error.value = null
  try {
    usuarios.value = await auth.fetchUsuarios()
  } catch (err) {
    error.value = err.detail || 'No autorizado o error al cargar usuarios'
  }
})
</script>
