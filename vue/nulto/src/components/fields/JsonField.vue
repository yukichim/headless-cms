<template>
  <div class="form-field">
    <label :for="field.key">{{ field.name }}</label>
    <textarea
      :id="field.key"
      v-model="jsonString"
      :placeholder="'{\n  \"key\": \"value\"\n}'"
      rows="6"
      @blur="validateJson"
    />
    <span v-if="jsonError" class="error">{{ jsonError }}</span>
    <span v-else-if="errors?.length" class="error">{{ errors[0] }}</span>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import type { FieldDefinition } from '@/stores/schema'

const props = defineProps<{
  field: FieldDefinition
  modelValue: any
  errors?: string[]
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: any): void
}>()

const jsonError = ref<string | null>(null)

const jsonString = computed({
  get: () => {
    try {
      return JSON.stringify(props.modelValue, null, 2)
    } catch {
      return ''
    }
  },
  set: (value) => {
    try {
      const parsed = JSON.parse(value)
      jsonError.value = null
      emit('update:modelValue', parsed)
    } catch (e) {
      jsonError.value = 'Invalid JSON format'
    }
  }
})

const validateJson = () => {
  try {
    JSON.parse(jsonString.value)
    jsonError.value = null
  } catch {
    jsonError.value = 'Invalid JSON format'
  }
}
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

textarea {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-family: monospace;
  resize: vertical;
}

.error {
  color: #dc3545;
  font-size: 0.875rem;
  margin-top: 0.25rem;
  display: block;
}
</style>
