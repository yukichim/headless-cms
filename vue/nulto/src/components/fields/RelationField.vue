<template>
  <div class="form-field">
    <label :for="field.key">{{ field.name }}</label>
    <select :id="field.key" v-model="modelValue">
      <option value="">選択してください</option>
      <option v-for="option in options" :key="option.id" :value="option.id">
        {{ option.title || option.name || option.id }}
      </option>
    </select>
    <span v-if="errors?.length" class="error">{{ errors[0] }}</span>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import type { FieldDefinition } from '@/stores/schema'

const props = defineProps<{
  field: FieldDefinition
  modelValue: string
  errors?: string[]
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
}>()

const options = ref<any[]>([])

const modelValue = computed({
  get: () => props.modelValue,
  set: (value) => emit('update:modelValue', value)
})

onMounted(async () => {
  // TODO: Fetch related content based on field.validationRules.relatedContentType
  const relatedType = props.field.validationRules?.relatedContentType
  if (relatedType) {
    try {
      const response = await fetch(`/api/v1/contents/${relatedType}`)
      options.value = await response.json()
    } catch (e) {
      console.error('Failed to fetch related content', e)
    }
  }
})
</script>

<style scoped>
.form-field {
  margin-bottom: 1rem;
}

label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
}

select {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.error {
  color: #dc3545;
  font-size: 0.875rem;
  margin-top: 0.25rem;
}
</style>
