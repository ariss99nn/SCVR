<template>
  <div class="container mt-4">
    <h2 class="mb-4">Veterinarios</h2>

    <div class="row">
      <div
        class="col-md-4 mb-4"
        v-for="vet in store.veterinarios"
        :key="vet.id"
      >
        <div class="card h-100">
          <img
            v-if="vet.imagen"
            :src="vet.imagen"
            class="card-img-top"
            alt="Imagen del veterinario"
            style="object-fit: cover; height: 200px;"
          />
          <div v-else class="bg-secondary text-white d-flex align-items-center justify-content-center" style="height: 200px;">
            <span>No hay imagen</span>
          </div>

          <div class="card-body d-flex flex-column">
            <h5 class="card-title">{{ vet.nombre }} {{ vet.apellido }}</h5>
            <p class="card-text mb-1"><strong>Email:</strong> {{ vet.email }}</p>
            <p class="card-text mb-1"><strong>Teléfono:</strong> {{ vet.telefono }}</p>
            <p class="card-text mb-1"><strong>Dirección:</strong> {{ vet.direccion }}</p>
            <p class="card-text"><strong>Disponible:</strong> {{ vet.disponible ? 'Sí' : 'No' }}</p>

            <!-- Mostrar botones solo si tiene permiso -->
            <div v-if="puedeEditar" class="mt-auto d-flex gap-2">
              <button class="btn btn-warning flex-grow-1" @click="editar(vet)">Editar</button>
              <button class="btn btn-danger flex-grow-1" @click="eliminar(vet.id)">Eliminar</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Mostrar formulario solo si tiene permiso -->
    <div v-if="puedeEditar" class="mt-4">
      <h3>{{ editando ? 'Editar veterinario' : 'Agregar nuevo veterinario' }}</h3>
      <form @submit.prevent="guardar" enctype="multipart/form-data">
        <div class="mb-3">
          <label class="form-label">Nombre</label>
          <input v-model="form.nombre" type="text" class="form-control" required />
        </div>

        <div class="mb-3">
          <label class="form-label">Apellido</label>
          <input v-model="form.apellido" type="text" class="form-control" required />
        </div>

        <div class="mb-3">
          <label class="form-label">Email</label>
          <input v-model="form.email" type="email" class="form-control" required />
        </div>

        <div class="mb-3">
          <label class="form-label">Teléfono</label>
          <input v-model="form.telefono" type="text" class="form-control" required />
        </div>

        <div class="mb-3">
          <label class="form-label">Dirección</label>
          <input v-model="form.direccion" type="text" class="form-control" required />
        </div>

        <div class="mb-3 form-check">
          <input v-model="form.disponible" type="checkbox" class="form-check-input" id="disponibleCheck" />
          <label class="form-check-label" for="disponibleCheck">Disponible</label>
        </div>

        <div class="mb-3">
          <label class="form-label">Imagen</label>
          <input type="file" class="form-control" @change="onFileChange" accept="image/*" />
        </div>

        <div v-if="preview" class="mb-3">
          <p>Vista previa:</p>
          <img :src="preview" alt="Preview" style="max-width: 200px; max-height: 200px;" />
        </div>

        <button type="submit" class="btn btn-primary">{{ editando ? 'Actualizar' : 'Agregar' }}</button>
        <button type="button" class="btn btn-secondary ms-2" v-if="editando" @click="cancelarEdicion">Cancelar</button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted, computed } from 'vue'
import { useVeterinariosStore } from '../store/veterinarios.js'
import { useAuthStore } from '../store/authstore.js' // Importa tu store de auth

const store = useVeterinariosStore()
const auth = useAuthStore()

// Computed que valida si el usuario es admin o veterinario para mostrar el form y botones
const puedeEditar = computed(() => {
  return auth.user?.rol === 'administrador' || auth.user?.rol === 'veterinario'
})

const form = reactive({
  id: null,
  nombre: '',
  apellido: '',
  email: '',
  telefono: '',
  direccion: '',
  disponible: true,
  imagen: null,
})

const preview = ref(null)
const editando = ref(false)

onMounted(() => {
  store.fetchVeterinarios()
  auth.loadFromStorage() // Asegurarse que cargue el usuario
})

function onFileChange(e) {
  const file = e.target.files[0]
  if (file) {
    form.imagen = file

    const reader = new FileReader()
    reader.onload = (e) => {
      preview.value = e.target.result
    }
    reader.readAsDataURL(file)
  } else {
    form.imagen = null
    preview.value = null
  }
}

function resetForm() {
  form.id = null
  form.nombre = ''
  form.apellido = ''
  form.email = ''
  form.telefono = ''
  form.direccion = ''
  form.disponible = true
  form.imagen = null
  preview.value = null
  editando.value = false
}

function editar(vet) {
  form.id = vet.id
  form.nombre = vet.nombre
  form.apellido = vet.apellido
  form.email = vet.email
  form.telefono = vet.telefono
  form.direccion = vet.direccion
  form.disponible = vet.disponible
  form.imagen = null
  preview.value = vet.imagen || null
  editando.value = true
}

function cancelarEdicion() {
  resetForm()
}

async function guardar() {
  try {
    const formData = new FormData()
    formData.append('nombre', form.nombre)
    formData.append('apellido', form.apellido)
    formData.append('email', form.email)
    formData.append('telefono', form.telefono)
    formData.append('direccion', form.direccion)
    formData.append('disponible', form.disponible ? 'true' : 'false')
    if (form.imagen) {
      formData.append('imagen', form.imagen)
    }

    if (editando.value) {
      await store.actualizarVeterinario(form.id, formData)
      alert('Veterinario actualizado')
    } else {
      await store.crearVeterinario(formData)
      alert('Veterinario creado')
    }

    await store.fetchVeterinarios()
    resetForm()
  } catch (error) {
    alert('Error al guardar veterinario')
    console.error(error)
  }
}

async function eliminar(id) {
  if (!confirm('¿Eliminar este veterinario?')) return
  try {
    await store.eliminarVeterinario(id)
    alert('Veterinario eliminado')
  } catch (error) {
    alert('Error al eliminar veterinario')
    console.error(error)
  }
}
</script>
