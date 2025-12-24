<template>
  <div class="form-field">
    <label :for="field.key">{{ field.name }}</label>
    <div class="image-upload">
      <input
        :id="field.key"
        type="file"
        accept="image/*"
        @change="handleFileChange"
      />
      <div v-if="modelValue" class="preview">
        <img :src="modelValue" :alt="field.name" />
        <button type="button" @click="clearImage">削除</button>
      </div>
    </div>
    <span v-if="errors?.length" class="error">{{ errors[0] }}</span>
  </div>
</template>

<script setup lang="ts">
import type { FieldDefinition } from '@/stores/schema'

const props = defineProps<{
  field: FieldDefinition
  modelValue: string
  errors?: string[]
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
}>()

const handleFileChange = (event: Event) => {
  const target = event.target as HTMLInputElement
  const file = target.files?.[0]
  if (file) {
    const reader = new FileReader()
    reader.onload = (e) => {
      emit('update:modelValue', e.target?.result as string)
    }
    reader.readAsDataURL(file)
  }
}

const clearImage = () => {
  emit('update:modelValue', '')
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

.image-upload input {
  margin-bottom: 0.5rem;
}

.preview {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
}

.preview img {
  max-width: 200px;
  max-height: 150px;
  object-fit: cover;
  border-radius: 4px;
}

.error {
  color: #dc3545;
  font-size: 0.875rem;
  margin-top: 0.25rem;
}
</style>
