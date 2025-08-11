// src/stores/citas.js
import { defineStore } from 'pinia'
import api from '../../../api/api.js'

export const useCitasStore = defineStore('citas', {
  state: () => ({
    citas: [],
  }),

  actions: {
    async fetchCitas() {
      const res = await api.get('/citas/')
      this.citas = res.data
      return this.citas
    },

    async crearCita(cita) {
      // cita es un objeto simple (no FormData)
      const res = await api.post('/citas/', cita)
      return res.data
    },

    async actualizarCita(id, datos) {
      const res = await api.put(`/citas/${id}/`, datos)
      return res.data
    },

    async eliminarCita(id) {
      await api.delete(`/citas/${id}/`)
    },
  },
})
