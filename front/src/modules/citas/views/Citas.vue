<template>
  <div class="container mt-4">
    <h2 class="mb-4">Citas</h2>

    <div class="row">
      <div
        class="col-md-6 mb-4"
        v-for="cita in store.citas"
        :key="cita.id"
      >
        <div class="card h-100">
          <div class="card-body d-flex flex-column">
            <h5 class="card-title">
              {{ cita.fecha }} - {{ cita.animal.nombre }} con {{ cita.veterinario.nombre }}
            </h5>
            <p class="card-text mb-1"><strong>Hora:</strong> {{ cita.hora || 'No definida' }}</p>
            <p class="card-text mb-1"><strong>Precio:</strong> ${{ cita.precio }}</p>
            <p class="card-text mb-3"><strong>Observaciones:</strong> {{ cita.observaciones }}</p>

            <div class="mt-auto d-flex gap-2">
              <button class="btn btn-warning flex-grow-1" @click="editar(cita)">Editar</button>
              <button class="btn btn-danger flex-grow-1" @click="eliminar(cita.id)">Eliminar</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="mt-4">
      <h3>{{ editando ? 'Editar cita' : 'Agregar nueva cita' }}</h3>
      <form @submit.prevent="guardar">
        <div class="mb-3">
          <label class="form-label">Fecha</label>
          <input v-model="form.fecha" type="date" class="form-control" required />
        </div>

        <div class="mb-3">
          <label class="form-label">Hora</label>
          <input v-model="form.hora" type="time" class="form-control" />
        </div>

        <div class="mb-3">
          <label class="form-label">Precio</label>
          <input v-model.number="form.precio" type="number" min="0" class="form-control" required />
        </div>

        <div class="mb-3">
          <label class="form-label">Observaciones</label>
          <textarea v-model="form.observaciones" class="form-control" rows="3" required></textarea>
        </div>

        <div class="mb-3">
          <label class="form-label">Animal</label>
          <select v-model="form.animal" class="form-select" required>
            <option disabled value="">Seleccione un animal</option>
            <option v-for="animal in animales" :key="animal.id" :value="animal.id">
              {{ animal.nombre }}
            </option>
          </select>
        </div>

        <div class="mb-3">
          <label class="form-label">Veterinario</label>
          <select v-model="form.veterinario" class="form-select" required>
            <option disabled value="">Seleccione un veterinario</option>
            <option v-for="vet in veterinarios" :key="vet.id" :value="vet.id">
              {{ vet.nombre }} {{ vet.apellido }}
            </option>
          </select>
        </div>

        <button type="submit" class="btn btn-primary">{{ editando ? 'Actualizar' : 'Agregar' }}</button>
        <button type="button" class="btn btn-secondary ms-2" v-if="editando" @click="cancelarEdicion">Cancelar</button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { useCitasStore } from '../store/citas.js'
import { useAnimalesStore } from '../../animales/store/animales.js'
import { useVeterinariosStore } from '../../veterinario/store/veterinarios.js'


const store = useCitasStore()
const animalesStore = useAnimalesStore()
const veterinariosStore = useVeterinariosStore()

const form = reactive({
  id: null,
  fecha: '',
  hora: '',
  precio: null,
  observaciones: '',
  animal: '',
  veterinario: '',
})

const editando = ref(false)

const animales = ref([])
const veterinarios = ref([])

onMounted(async () => {
  await store.fetchCitas()
  animales.value = await animalesStore.fetchAnimales()
  veterinarios.value = await veterinariosStore.fetchVeterinarios()
})

function editar(cita) {
  form.id = cita.id
  form.fecha = cita.fecha
  form.hora = cita.hora || ''
  form.precio = cita.precio
  form.observaciones = cita.observaciones
  form.animal = cita.animal.id
  form.veterinario = cita.veterinario.id
  editando.value = true
}

function cancelarEdicion() {
  form.id = null
  form.fecha = ''
  form.hora = ''
  form.precio = null
  form.observaciones = ''
  form.animal = ''
  form.veterinario = ''
  editando.value = false
}

async function guardar() {
  try {
    const payload = {
      fecha: form.fecha,
      hora: form.hora || null,
      precio: form.precio,
      observaciones: form.observaciones,
      animal: form.animal,
      veterinario: form.veterinario,
    }

    if (editando.value) {
      await store.actualizarCita(form.id, payload)
      alert('Cita actualizada')
    } else {
      await store.crearCita(payload)
      alert('Cita creada')
    }

    await store.fetchCitas()
    cancelarEdicion()
  } catch (error) {
    alert('Error al guardar la cita')
    console.error(error)
  }
}

async function eliminar(id) {
  if (!confirm('¿Eliminar esta cita?')) return
  try {
    await store.eliminarCita(id)
    alert('Cita eliminada')
    await store.fetchCitas()
  } catch (error) {
    alert('Error al eliminar la cita')
    console.error(error)
  }
}
</script>
