<template>
  <div class="container mt-5" style="max-width: 500px;">
    <h2>Perfil de Usuario</h2>
    <form @submit.prevent="handleUpdate" novalidate>
      <div class="mb-3">
        <label class="form-label">Usuario</label>
        <input v-model="form.username" type="text" class="form-control" disabled />
      </div>

      <div class="mb-3">
        <label class="form-label">Email</label>
        <input v-model="form.email" type="email" class="form-control" required />
      </div>

      <div class="mb-3">
        <label class="form-label">Nombre</label>
        <input v-model="form.nombre" type="text" class="form-control" required />
      </div>

      <div class="mb-3">
        <label class="form-label">Apellido</label>
        <input v-model="form.apellido" type="text" class="form-control" required />
      </div>

      <div class="mb-3">
        <label class="form-label">Teléfono</label>
        <input v-model="form.telefono" type="text" class="form-control" />
      </div>

      <div class="mb-3">
        <label class="form-label">Dirección</label>
        <input v-model="form.direccion" type="text" class="form-control" />
      </div>

      <div v-if="error" class="alert alert-danger">{{ error }}</div>
      <div v-if="success" class="alert alert-success">Perfil actualizado correctamente</div>

      <button type="submit" class="btn btn-primary">Actualizar</button>
    </form>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { useAuthStore } from '../../../store/authstore.js'

const auth = useAuthStore()
const form = reactive({
  username: '',
  email: '',
  nombre: '',
  apellido: '',
  telefono: '',
  direccion: '',
})

const error = ref(null)
const success = ref(false)

onMounted(() => {
  if (auth.user) {
    Object.assign(form, auth.user)
  }
})

async function handleUpdate() {
  error.value = null
  success.value = false
  try {
    await auth.updateProfile(form)
    success.value = true
  } catch (err) {
    error.value = err.detail || 'Error al actualizar perfil'
  }
}
</script>
