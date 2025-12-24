<template>
  <div class="form-field">
    <label :for="field.key">{{ field.name }}</label>
    <input
      :id="field.key"
      v-model.number="modelValue"
      type="number"
      :placeholder="field.name"
      :min="field.validationRules?.min"
      :max="field.validationRules?.max"
    />
    <span v-if="errors?.length" class="error">{{ errors[0] }}</span>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { FieldDefinition } from '@/stores/schema'

const props = defineProps<{
  field: FieldDefinition
  modelValue: number
  errors?: string[]
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: number): void
}>()

const modelValue = computed({
  get: () => props.modelValue,
  set: (value) => emit('update:modelValue', value)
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

input {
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
