<template>
  <div class="content-table">
    <table>
      <thead>
        <tr>
          <th v-for="column in columns" :key="column.key">
            {{ column.label }}
          </th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in items" :key="item.id" @click="$emit('row-click', item)">
          <td v-for="column in columns" :key="column.key">
            <slot :name="`cell-${column.key}`" :item="item" :column="column">
              {{ item[column.key] }}
            </slot>
          </td>
        </tr>
        <tr v-if="items.length === 0">
          <td :colspan="columns.length" class="empty-message">
            データがありません
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup lang="ts">
export interface Column {
  key: string
  label: string
}

defineProps<{
  items: any[]
  columns: Column[]
}>()

defineEmits<{
  (e: 'row-click', item: any): void
}>()
</script>

<style scoped>
.content-table {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  padding: 0.75rem 1rem;
  text-align: left;
  border-bottom: 1px solid #e9ecef;
}

th {
  background: #f8f9fa;
  font-weight: 600;
  color: #666;
  font-size: 0.875rem;
  text-transform: uppercase;
}

tr:hover {
  background: #f8f9fa;
  cursor: pointer;
}

.empty-message {
  text-align: center;
  color: #999;
  padding: 2rem;
}
</style>
