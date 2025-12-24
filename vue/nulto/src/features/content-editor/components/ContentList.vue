<template>
  <div class="content-list">
    <div v-if="loading" class="loading">読み込み中...</div>
    
    <div v-else-if="items.length === 0" class="empty">
      コンテンツがありません
    </div>
    
    <div v-else class="list-items">
      <div
        v-for="item in items"
        :key="item.id"
        class="list-item-wrapper"
        @click="$emit('item-click', item)"
      >
        <slot name="item" :item="item">
          <div class="default-item">{{ item.title || item.id }}</div>
        </slot>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  items: any[]
  loading?: boolean
}>()

defineEmits<{
  (e: 'item-click', item: any): void
}>()
</script>

<style scoped>
.content-list {
  min-height: 200px;
}

.loading, .empty {
  text-align: center;
  padding: 3rem;
  color: #666;
}

.list-items {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.list-item-wrapper {
  cursor: pointer;
}

.default-item {
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 4px;
}
</style>
