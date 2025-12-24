<template>
  <DefaultLayout>
    <div class="page-header">
      <h1>コンテンツ一覧</h1>
      <div class="header-actions">
        <select v-model="selectedSchemaId" class="schema-select">
          <option value="">すべてのスキーマ</option>
          <option v-for="schema in schemas" :key="schema.id" :value="schema.id">
            {{ schema.name }}
          </option>
        </select>
        <button class="btn-primary" @click="openCreateModal" :disabled="!selectedSchemaId">
          新規コンテンツ作成
        </button>
      </div>
    </div>
    
    <ContentList
      :items="contents"
      :loading="loading"
      @item-click="openContent"
    >
      <template #item="{ item }">
        <ContentListItem
          :item="item"
          @edit="editContent(item.id)"
          @delete="deleteContent(item.id)"
        />
      </template>
    </ContentList>
    
    <div class="pagination">
      <button :disabled="page === 1" @click="page--">前へ</button>
      <span>{{ page }} / {{ totalPages }}</span>
      <button :disabled="page === totalPages" @click="page++">次へ</button>
    </div>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { DefaultLayout } from '@/layouts'
import ContentList from '@/features/content-editor/components/ContentList.vue'
import ContentListItem from '@/features/content-editor/components/ContentListItem.vue'
import { useSchemaStore } from '@/stores/schema'
import { useContentFetcher } from '@/composables/useContentFetcher'

const router = useRouter()
const schemaStore = useSchemaStore()

const selectedSchemaId = ref('')
const page = ref(1)
const totalPages = ref(1)

const schemas = computed(() => schemaStore.schemas)

const apiUrl = computed(() => {
  if (selectedSchemaId.value) {
    return `/api/v1/contents/${selectedSchemaId.value}?page=${page.value}`
  }
  return `/api/v1/contents?page=${page.value}`
})

const { data: contents, loading, execute } = useContentFetcher<any[]>(apiUrl.value)

watch([selectedSchemaId, page], () => {
  execute()
})

const openCreateModal = () => {
  router.push(`/contents/new?schema=${selectedSchemaId.value}`)
}

const openContent = (item: any) => {
  router.push(`/contents/${item.id}`)
}

const editContent = (id: string) => {
  router.push(`/contents/${id}/edit`)
}

const deleteContent = async (id: string) => {
  if (confirm('このコンテンツを削除しますか？')) {
    // TODO: Delete content
    execute()
  }
}

onMounted(() => {
  schemaStore.fetchSchemas()
})
</script>

<style scoped>
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.header-actions {
  display: flex;
  gap: 1rem;
}

.schema-select {
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.btn-primary {
  background: #0066cc;
  color: white;
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.btn-primary:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 1rem;
  margin-top: 2rem;
}

.pagination button {
  padding: 0.5rem 1rem;
  border: 1px solid #ddd;
  background: white;
  cursor: pointer;
}

.pagination button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
