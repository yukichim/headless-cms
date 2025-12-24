import { computed } from 'vue'
import { useAuthStore } from '@/stores/auth'

export function useAuth() {
  const authStore = useAuthStore()

  const isAuthenticated = computed(() => !!authStore.token)
  const currentUser = computed(() => authStore.user)
  const userRole = computed(() => authStore.user?.role)

  const hasPermission = (resource: string, action: string) => {
    if (!authStore.user) return false
    return authStore.user.permissions.some(
      (p) => p.resource === resource && p.action === action
    )
  }

  const hasRole = (role: string) => {
    return authStore.user?.role === role
  }

  const login = async (email: string, password: string) => {
    return authStore.login(email, password)
  }

  const logout = () => {
    authStore.logout()
  }

  return {
    isAuthenticated,
    currentUser,
    userRole,
    hasPermission,
    hasRole,
    login,
    logout
  }
}
