import { ref, computed } from 'vue'
import { defineStore } from 'pinia'

export interface FieldDefinition {
  id: string
  name: string
  key: string
  type: 'Text' | 'RichText' | 'Number' | 'Image' | 'Relation' | 'JSON' | 'Boolean' | 'Date'
  validationRules: Record<string, any>
  order: number
}

export interface Schema {
  id: string
  projectId: string
  name: string
  slug: string
  isSingleton: boolean
  fields: FieldDefinition[]
  createdAt: string
  updatedAt: string
}

export const useSchemaStore = defineStore('schema', () => {
  const schemas = ref<Schema[]>([])
  const currentSchema = ref<Schema | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  const schemaById = computed(() => {
    return (id: string) => schemas.value.find(s => s.id === id)
  })

  const schemaBySlug = computed(() => {
    return (slug: string) => schemas.value.find(s => s.slug === slug)
  })

  const fetchSchemas = async () => {
    loading.value = true
    error.value = null
    
    try {
      const response = await fetch('/api/v1/schemas')
      if (!response.ok) throw new Error('Failed to fetch schemas')
      schemas.value = await response.json()
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Unknown error'
    } finally {
      loading.value = false
    }
  }

  const fetchSchema = async (id: string) => {
    loading.value = true
    error.value = null
    
    try {
      const response = await fetch(`/api/v1/schemas/${id}`)
      if (!response.ok) throw new Error('Failed to fetch schema')
      currentSchema.value = await response.json()
      return currentSchema.value
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Unknown error'
      return null
    } finally {
      loading.value = false
    }
  }

  const createSchema = async (data: Partial<Schema>) => {
    loading.value = true
    error.value = null
    
    try {
      const response = await fetch('/api/v1/schemas', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      })
      if (!response.ok) throw new Error('Failed to create schema')
      const newSchema = await response.json()
      schemas.value.push(newSchema)
      return newSchema
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Unknown error'
      throw e
    } finally {
      loading.value = false
    }
  }

  const updateSchema = async (id: string, data: Partial<Schema>) => {
    loading.value = true
    error.value = null
    
    try {
      const response = await fetch(`/api/v1/schemas/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      })
      if (!response.ok) throw new Error('Failed to update schema')
      const updated = await response.json()
      const index = schemas.value.findIndex(s => s.id === id)
      if (index !== -1) {
        schemas.value[index] = updated
      }
      return updated
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Unknown error'
      throw e
    } finally {
      loading.value = false
    }
  }

  const deleteSchema = async (id: string) => {
    loading.value = true
    error.value = null
    
    try {
      const response = await fetch(`/api/v1/schemas/${id}`, {
        method: 'DELETE'
      })
      if (!response.ok) throw new Error('Failed to delete schema')
      schemas.value = schemas.value.filter(s => s.id !== id)
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Unknown error'
      throw e
    } finally {
      loading.value = false
    }
  }

  return {
    schemas,
    currentSchema,
    loading,
    error,
    schemaById,
    schemaBySlug,
    fetchSchemas,
    fetchSchema,
    createSchema,
    updateSchema,
    deleteSchema
  }
})
