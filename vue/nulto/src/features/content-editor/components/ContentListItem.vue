<template>
  <div class="content-list-item">
    <div class="item-main">
      <h3 class="item-title">{{ item.title || 'Untitled' }}</h3>
      <p class="item-meta">
        <span class="status" :class="`status-${item.status?.toLowerCase()}`">
          {{ statusLabel }}
        </span>
        <span class="date">{{ formattedDate }}</span>
      </p>
    </div>
    <div class="item-actions">
      <button @click.stop="$emit('edit', item.id)">編集</button>
      <button @click.stop="$emit('delete', item.id)" class="btn-danger">削除</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{
  item: {
    id: string
    title?: string
    status?: string
    updatedAt?: string
  }
}>()

defineEmits<{
  (e: 'edit', id: string): void
  (e: 'delete', id: string): void
}>()

const statusLabel = computed(() => {
  const labels: Record<string, string> = {
    draft: '下書き',
    published: '公開',
    archived: 'アーカイブ'
  }
  return labels[props.item.status?.toLowerCase() || 'draft'] || props.item.status
})

const formattedDate = computed(() => {
  if (!props.item.updatedAt) return ''
  return new Date(props.item.updatedAt).toLocaleDateString('ja-JP')
})
</script>

<style scoped>
.content-list-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
  background: white;
  border: 1px solid #e9ecef;
  border-radius: 4px;
}

.content-list-item:hover {
  background: #f8f9fa;
}

.item-title {
  margin: 0 0 0.25rem 0;
  font-size: 1rem;
}

.item-meta {
  margin: 0;
  font-size: 0.875rem;
  color: #666;
  display: flex;
  gap: 1rem;
}

.status {
  padding: 0.125rem 0.5rem;
  border-radius: 4px;
  font-size: 0.75rem;
}

.status-draft {
  background: #fff3cd;
  color: #856404;
}

.status-published {
  background: #d4edda;
  color: #155724;
}

.status-archived {
  background: #e2e3e5;
  color: #383d41;
}

.item-actions {
  display: flex;
  gap: 0.5rem;
}

.item-actions button {
  padding: 0.25rem 0.75rem;
  border: 1px solid #ddd;
  background: white;
  border-radius: 4px;
  cursor: pointer;
}

.btn-danger {
  color: #dc3545;
  border-color: #dc3545;
}
</style>
