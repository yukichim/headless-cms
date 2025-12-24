import { useNotificationStore, type NotificationType } from '@/stores/notification'

export function useNotification() {
  const store = useNotificationStore()

  const notify = (message: string, type: NotificationType = 'info', duration = 5000) => {
    store.add({ message, type, duration })
  }

  const success = (message: string, duration = 5000) => {
    notify(message, 'success', duration)
  }

  const error = (message: string, duration = 5000) => {
    notify(message, 'error', duration)
  }

  const warning = (message: string, duration = 5000) => {
    notify(message, 'warning', duration)
  }

  const info = (message: string, duration = 5000) => {
    notify(message, 'info', duration)
  }

  const remove = (id: string) => {
    store.remove(id)
  }

  const clear = () => {
    store.clear()
  }

  return {
    notify,
    success,
    error,
    warning,
    info,
    remove,
    clear
  }
}
