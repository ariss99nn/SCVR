<template>
  <div class="container mt-5" style="max-width: 500px;">
    <h2>Registro</h2>
    <form @submit.prevent="handleRegister" novalidate>
      <div class="mb-3">
        <label class="form-label">Usuario</label>
        <input v-model="form.username" type="text" class="form-control" required />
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

      <div class="mb-3">
        <label class="form-label">Contraseña</label>
        <input v-model="form.password" type="password" class="form-control" required />
      </div>

      <div class="mb-3">
        <label class="form-label">Confirmar Contraseña</label>
        <input v-model="form.password2" type="password" class="form-control" required />
      </div>

      <div v-if="error" class="alert alert-danger">{{ error }}</div>
      <button type="submit" class="btn btn-success">Registrar</button>
    </form>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useAuthStore } from '../../../store/authstore.js'
import { useRouter } from 'vue-router'

const form = reactive({
  username: '',
  email: '',
  nombre: '',
  apellido: '',
  telefono: '',
  direccion: '',
  password: '',
  password2: '',
})

const error = ref(null)
const auth = useAuthStore()
const router = useRouter()

async function handleRegister() {
  error.value = null
  try {
    await auth.register(form)
    router.push('/perfil')
  } catch (err) {
    if (typeof err === 'object') {
      error.value = Object.values(err).flat().join(', ')
    } else {
      error.value = 'Error en el registro'
    }
  }
}
</script>
