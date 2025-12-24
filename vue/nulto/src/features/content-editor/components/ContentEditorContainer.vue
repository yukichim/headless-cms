<template>
  <div class="content-editor-container">
    <SchemaProvider :schema="schema">
      <div class="editor-header">
        <h1>{{ isNew ? '新規作成' : '編集' }}</h1>
        <div class="header-actions">
          <button class="btn-secondary" @click="saveDraft" :disabled="saving">
            下書き保存
          </button>
          <button class="btn-primary" @click="publish" :disabled="saving">
            公開
          </button>
        </div>
      </div>
      
      <ContentForm
        v-model="formData"
        :schema="schema"
        :errors="errors"
        @submit="handleSubmit"
      />
    </SchemaProvider>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, provide } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import ContentForm from './ContentForm.vue'
import SchemaProvider from './SchemaProvider.vue'
import { useSchemaStore, type Schema } from '@/stores/schema'
import { useContentMutation } from '@/composables/useContentFetcher'
import { useNotification } from '@/composables/useNotification'

const route = useRoute()
const router = useRouter()
const schemaStore = useSchemaStore()
const { success, error: notifyError } = useNotification()

const contentId = computed(() => route.params.id as string)
const schemaId = computed(() => route.query.schema as string || route.params.schemaId as string)
const isNew = computed(() => !contentId.value || contentId.value === 'new')

const schema = ref<Schema | null>(null)
const formData = ref<Record<string, any>>({})
const errors = ref<Record<string, string[]>>({})
const saving = ref(false)

const { mutate } = useContentMutation<any>(`/api/v1/contents/${schemaId.value}`)

const saveDraft = async () => {
  await save('Draft')
}

const publish = async () => {
  await save('Published')
}

const save = async (status: string) => {
  saving.value = true
  errors.value = {}
  
  try {
    const payload = {
      ...formData.value,
      status
    }
    
    if (isNew.value) {
      await mutate(payload, 'POST')
      success('コンテンツを作成しました')
    } else {
      await mutate(payload, 'PUT')
      success('コンテンツを更新しました')
    }
    
    router.push('/contents')
  } catch (e: any) {
    if (e.errors) {
      errors.value = e.errors
    }
    notifyError('保存に失敗しました')
  } finally {
    saving.value = false
  }
}

const handleSubmit = () => {
  publish()
}

onMounted(async () => {
  if (schemaId.value) {
    schema.value = await schemaStore.fetchSchema(schemaId.value)
  }
  
  if (!isNew.value && contentId.value) {
    // Fetch existing content
    try {
      const response = await fetch(`/api/v1/contents/${contentId.value}`)
      if (response.ok) {
        formData.value = await response.json()
      }
    } catch (e) {
      notifyError('コンテンツの読み込みに失敗しました')
    }
  }
})
</script>

<style scoped>
.content-editor-container {
  max-width: 800px;
}

.editor-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.header-actions {
  display: flex;
  gap: 0.5rem;
}

.btn-primary, .btn-secondary {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.btn-primary {
  background: #0066cc;
  color: white;
}

.btn-secondary {
  background: #6c757d;
  color: white;
}

.btn-primary:disabled, .btn-secondary:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
