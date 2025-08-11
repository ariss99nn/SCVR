// src/stores/usuarios.js
import { defineStore } from 'pinia'
import api from '../../../api/api.js'
import { useAuthStore } from '../../../store/authstore.js'

export const useUsuariosStore = defineStore('usuarios', {
  state: () => ({
    usuarios: [],
  }),

  actions: {
    async fetchUsuarios() {
      const auth = useAuthStore()
      if (!auth.isAdmin) throw new Error('No autorizado')
      const res = await api.get('/usuarios/')
      this.usuarios = res.data
      return this.usuarios
    },

    async crearUsuario(usuario) {
      const auth = useAuthStore()
      if (!auth.isAdmin) throw new Error('No autorizado')
      const res = await api.post('/usuarios/', usuario)
      return res.data
    },

    async actualizarUsuario(id, datos) {
      const auth = useAuthStore()
      if (!auth.isAdmin) throw new Error('No autorizado')
      const res = await api.put(`/usuarios/${id}/`, datos)
      return res.data
    },

    async eliminarUsuario(id) {
      const auth = useAuthStore()
      if (!auth.isAdmin) throw new Error('No autorizado')
      await api.delete(`/usuarios/${id}/`)
    },
  },
})
