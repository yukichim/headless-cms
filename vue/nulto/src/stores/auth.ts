import { ref, computed } from 'vue'
import { defineStore } from 'pinia'

export interface Permission {
  resource: string
  action: string
}

export interface User {
  id: string
  email: string
  role: 'Admin' | 'Editor' | 'Viewer'
  permissions: Permission[]
}

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(localStorage.getItem('token'))
  const user = ref<User | null>(null)
  const loading = ref(false)

  const isAuthenticated = computed(() => !!token.value)

  const setToken = (newToken: string | null) => {
    token.value = newToken
    if (newToken) {
      localStorage.setItem('token', newToken)
    } else {
      localStorage.removeItem('token')
    }
  }

  const login = async (email: string, password: string) => {
    loading.value = true
    try {
      const response = await fetch('/api/v1/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      })

      if (!response.ok) {
        throw new Error('Login failed')
      }

      const data = await response.json()
      setToken(data.token)
      user.value = data.user
      return data
    } finally {
      loading.value = false
    }
  }

  const logout = () => {
    setToken(null)
    user.value = null
  }

  const fetchUser = async () => {
    if (!token.value) return

    try {
      const response = await fetch('/api/v1/auth/me', {
        headers: {
          Authorization: `Bearer ${token.value}`,
        },
      })

      if (response.ok) {
        user.value = await response.json()
      } else {
        logout()
      }
    } catch {
      logout()
    }
  }

  return {
    token,
    user,
    loading,
    isAuthenticated,
    login,
    logout,
    fetchUser,
  }
})
