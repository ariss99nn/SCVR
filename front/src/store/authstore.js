// src/stores/auth.js
import { defineStore } from 'pinia'
import api from '../api/api.js'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    accessToken: null,
    refreshToken: null,
  }),

  getters: {
    isAuthenticated: (state) => !!state.accessToken,
    isAdmin: (state) => state.user?.rol === 'administrador',
  },

  actions: {
    async login(credentials) {
      try {
        const res = await api.post('/login/', credentials)
        this.accessToken = res.data.access
        this.refreshToken = res.data.refresh
        this.user = res.data.usuario

        localStorage.setItem('accessToken', this.accessToken)
        localStorage.setItem('refreshToken', this.refreshToken)
        localStorage.setItem('user', JSON.stringify(this.user))
      } catch (error) {
        throw error.response?.data || { detail: 'Error desconocido' }
      }
    },

    logout() {
      this.user = null
      this.accessToken = null
      this.refreshToken = null
      localStorage.clear()
    },

    loadFromStorage() {
      const access = localStorage.getItem('accessToken')
      const refresh = localStorage.getItem('refreshToken')
      const user = localStorage.getItem('user')

      if (access && refresh && user) {
        this.accessToken = access
        this.refreshToken = refresh
        this.user = JSON.parse(user)
      }
    },

    async register(data) {
      try {
        const res = await api.post('/usuarios/registro/', data)
        this.accessToken = res.data.access
        this.refreshToken = res.data.refresh
        this.user = res.data.usuario

        localStorage.setItem('accessToken', this.accessToken)
        localStorage.setItem('refreshToken', this.refreshToken)
        localStorage.setItem('user', JSON.stringify(this.user))
      } catch (error) {
        throw error.response?.data || { detail: 'Error desconocido' }
      }
    },

    // Acción para obtener los datos del perfil actual del usuario autenticado
    async fetchPerfil() {
      try {
        const res = await api.get('/usuarios/perfil/')
        this.user = res.data
        localStorage.setItem('user', JSON.stringify(this.user))
      } catch (error) {
        throw error.response?.data || { detail: 'Error al obtener perfil' }
      }
    },

    // Acción para actualizar el perfil del usuario autenticado
    async updatePerfil(data) {
      try {
        const res = await api.put('/usuarios/perfil/', data)
        this.user = res.data
        localStorage.setItem('user', JSON.stringify(this.user))
      } catch (error) {
        throw error.response?.data || { detail: 'Error al actualizar perfil' }
      }
    },
  },
})
