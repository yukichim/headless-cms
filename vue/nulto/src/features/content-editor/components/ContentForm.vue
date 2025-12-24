<template>
  <form @submit.prevent="$emit('submit')" class="content-form">
    <FieldRenderer
      v-for="field in sortedFields"
      :key="field.id"
      :field="field"
      v-model="formData[field.key]"
      :errors="errors[field.key]"
    />
    
    <div class="form-actions">
      <slot name="actions">
        <button type="submit" class="btn-primary">保存</button>
      </slot>
    </div>
  </form>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import FieldRenderer from '@/components/FieldRenderer.vue'
import type { Schema } from '@/stores/schema'

const props = defineProps<{
  modelValue: Record<string, any>
  schema: Schema | null
  errors?: Record<string, string[]>
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: Record<string, any>): void
  (e: 'submit'): void
}>()

const formData = computed({
  get: () => props.modelValue,
  set: (value) => emit('update:modelValue', value)
})

const sortedFields = computed(() => {
  if (!props.schema?.fields) return []
  return [...props.schema.fields].sort((a, b) => a.order - b.order)
})
</script>

<style scoped>
.content-form {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  border: 1px solid #e9ecef;
}

.form-actions {
  margin-top: 2rem;
  padding-top: 1rem;
  border-top: 1px solid #e9ecef;
}

.btn-primary {
  background: #0066cc;
  color: white;
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}
</style>
