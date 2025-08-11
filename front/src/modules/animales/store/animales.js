// src/stores/animales.js
import { defineStore } from 'pinia'
import api from '../../../api/api.js'  // tu instancia de Axios configurada con token

export const useAnimalesStore = defineStore('animales', {
  state: () => ({
    animales: [],
  }),

  actions: {
    // Obtener lista de animales
    async fetchAnimales() {
      try {
        const res = await api.get('/animales/')  // ruta backend para listar animales
        this.animales = res.data
      } catch (error) {
        console.error('Error al obtener animales:', error)
        throw error
      }
    },

    // Crear un nuevo animal
    async crearAnimal(datos) {
      try {
        const res = await api.post('/animales/', datos)
        this.animales.push(res.data)
        return res.data
      } catch (error) {
        console.error('Error al crear animal:', error)
        throw error
      }
    },

    // Actualizar animal por ID
    async actualizarAnimal(id, datos) {
      try {
        const res = await api.put(`/animales/${id}/`, datos)
        // Actualiza localmente el animal modificado
        const index = this.animales.findIndex(a => a.id === id)
        if (index !== -1) this.animales[index] = res.data
        return res.data
      } catch (error) {
        console.error('Error al actualizar animal:', error)
        throw error
      }
    },

    // Eliminar animal por ID
    async eliminarAnimal(id) {
      try {
        await api.delete(`/animales/${id}/`)
        this.animales = this.animales.filter(a => a.id !== id)
      } catch (error) {
        console.error('Error al eliminar animal:', error)
        throw error
      }
    },
  },
})
