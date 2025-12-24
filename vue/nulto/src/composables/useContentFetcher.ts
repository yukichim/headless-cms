import { ref, type Ref } from 'vue'

interface FetchState<T> {
  data: Ref<T | null>
  error: Ref<string | null>
  loading: Ref<boolean>
}

interface UseContentFetcherOptions {
  immediate?: boolean
}

export function useContentFetcher<T = unknown>(
  url: string,
  options: UseContentFetcherOptions = {}
): FetchState<T> & { execute: () => Promise<void> } {
  const data = ref<T | null>(null) as Ref<T | null>
  const error = ref<string | null>(null)
  const loading = ref(false)

  const execute = async () => {
    loading.value = true
    error.value = null
    
    try {
      const response = await fetch(url)
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }
      data.value = await response.json()
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Unknown error occurred'
    } finally {
      loading.value = false
    }
  }

  if (options.immediate) {
    execute()
  }

  return {
    data,
    error,
    loading,
    execute
  }
}

export function useContentMutation<TInput, TOutput = unknown>(url: string) {
  const data = ref<TOutput | null>(null) as Ref<TOutput | null>
  const error = ref<string | null>(null)
  const loading = ref(false)

  const mutate = async (input: TInput, method: 'POST' | 'PUT' | 'DELETE' = 'POST') => {
    loading.value = true
    error.value = null
    
    try {
      const response = await fetch(url, {
        method,
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(input)
      })
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }
      data.value = await response.json()
      return data.value
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Unknown error occurred'
      throw e
    } finally {
      loading.value = false
    }
  }

  return {
    data,
    error,
    loading,
    mutate
  }
}
