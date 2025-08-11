<template>
  <div class="container mt-4">
    <h2 class="mb-4">Animales</h2>

    <div class="row">
      <div
        class="col-md-4 mb-4"
        v-for="animal in store.animales"
        :key="animal.id"
      >
        <div class="card h-100">
          <img
            v-if="animal.imagen"
            :src="animal.imagen"
            class="card-img-top"
            alt="Imagen del animal"
            style="object-fit: cover; height: 200px;"
          />
          <div v-else class="bg-secondary text-white d-flex align-items-center justify-content-center" style="height: 200px;">
            <span>No hay imagen</span>
          </div>

          <div class="card-body d-flex flex-column">
            <h5 class="card-title">{{ animal.nombre }}</h5>
            <p class="card-text mb-1"><strong>Raza:</strong> {{ animal.raza }}</p>
            <p class="card-text mb-1"><strong>Color:</strong> {{ animal.color }}</p>
            <p class="card-text"><strong>Peso:</strong> {{ animal.peso }} kg</p>

            <div class="mt-auto d-flex gap-2">
              <button class="btn btn-warning flex-grow-1" @click="editar(animal)">Editar</button>
              <button class="btn btn-danger flex-grow-1" @click="eliminar(animal.id)">Eliminar</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="mt-4">
      <h3>{{ editando ? 'Editar animal' : 'Agregar nuevo animal' }}</h3>
      <form @submit.prevent="guardar">
        <div class="mb-3">
          <label class="form-label">Nombre</label>
          <input v-model="form.nombre" type="text" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">Raza</label>
          <input v-model="form.raza" type="text" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">Color</label>
          <input v-model="form.color" type="text" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">Peso (kg)</label>
          <input v-model.number="form.peso" type="number" class="form-control" required min="0" />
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
import { reactive, ref, onMounted } from 'vue'
import { useAnimalesStore } from '../store/animales.js'

const store = useAnimalesStore()

// Estado del formulario
const form = reactive({
  id: null,
  nombre: '',
  raza: '',
  color: '',
  peso: null,
  imagen: null, // archivo
})

const preview = ref(null)
const editando = ref(false)

// Cargar animales al montar
onMounted(() => {
  store.fetchAnimales()
})

// Maneja selección de archivo
function onFileChange(e) {
  const file = e.target.files[0]
  if (file) {
    form.imagen = file

    // Crear preview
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

// Limpiar formulario
function resetForm() {
  form.id = null
  form.nombre = ''
  form.raza = ''
  form.color = ''
  form.peso = null
  form.imagen = null
  preview.value = null
  editando.value = false
}

// Cargar datos para edición
function editar(animal) {
  form.id = animal.id
  form.nombre = animal.nombre
  form.raza = animal.raza
  form.color = animal.color
  form.peso = animal.peso
  form.imagen = null
  preview.value = animal.imagen || null
  editando.value = true
}

// Cancelar edición
function cancelarEdicion() {
  resetForm()
}

// Guardar (crear o actualizar)
async function guardar() {
  try {
    const formData = new FormData()
    formData.append('nombre', form.nombre)
    formData.append('raza', form.raza)
    formData.append('color', form.color)
    formData.append('peso', form.peso)
    if (form.imagen) {
      formData.append('imagen', form.imagen)
    }

    if (editando.value) {
      await store.actualizarAnimal(form.id, formData)
      alert('Animal actualizado')
    } else {
      await store.crearAnimal(formData)
      alert('Animal creado')
    }

    await store.fetchAnimales()
    resetForm()
  } catch (error) {
    alert('Error al guardar animal')
    console.error(error)
  }
}

// Eliminar animal
async function eliminar(id) {
  if (!confirm('¿Eliminar este animal?')) return
  try {
    await store.eliminarAnimal(id)
    alert('Animal eliminado')
  } catch (error) {
    alert('Error al eliminar animal')
    console.error(error)
  }
}
</script>
