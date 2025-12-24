<template>
  <DefaultLayout>
    <div class="page-header">
      <h1>スキーマ一覧</h1>
      <button class="btn-primary" @click="openCreateModal">
        新規スキーマ作成
      </button>
    </div>
    
    <div v-if="loading" class="loading">読み込み中...</div>
    
    <div v-else-if="error" class="error">{{ error }}</div>
    
    <ContentTable
      v-else
      :items="schemas"
      :columns="columns"
    >
      <template #cell-actions="{ item }">
        <button @click="editSchema(item.id)">編集</button>
        <button @click="deleteSchema(item.id)">削除</button>
      </template>
    </ContentTable>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { DefaultLayout } from '@/layouts'
import ContentTable from '@/components/ContentTable.vue'
import { useContentFetcher } from '@/composables/useContentFetcher'
import { useSchemaStore } from '@/stores/schema'

const router = useRouter()
const schemaStore = useSchemaStore()

const { data: schemas, loading, error, execute } = useContentFetcher<any[]>(
  '/api/v1/schemas',
  { immediate: true }
)

const columns = [
  { key: 'name', label: '名前' },
  { key: 'slug', label: 'スラッグ' },
  { key: 'fieldCount', label: 'フィールド数' },
  { key: 'updatedAt', label: '更新日時' },
  { key: 'actions', label: '操作' }
]

const openCreateModal = () => {
  router.push('/schemas/new')
}

const editSchema = (id: string) => {
  router.push(`/schemas/${id}`)
}

const deleteSchema = async (id: string) => {
  if (confirm('このスキーマを削除しますか？')) {
    await schemaStore.deleteSchema(id)
    execute()
  }
}

onMounted(() => {
  execute()
})
</script>

<style scoped>
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.btn-primary {
  background: #0066cc;
  color: white;
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.loading, .error {
  padding: 2rem;
  text-align: center;
}

.error {
  color: #dc3545;
}
</style>
