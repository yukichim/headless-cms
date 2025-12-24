<template>
  <component
    :is="fieldComponent"
    v-model="modelValue"
    :field="field"
    :errors="errors"
  />
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { FieldDefinition } from '@/stores/schema'
import TextField from './fields/TextField.vue'
import RichTextField from './fields/RichTextField.vue'
import NumberField from './fields/NumberField.vue'
import ImageField from './fields/ImageField.vue'
import RelationField from './fields/RelationField.vue'
import JsonField from './fields/JsonField.vue'
import BooleanField from './fields/BooleanField.vue'
import DateField from './fields/DateField.vue'

const props = defineProps<{
  field: FieldDefinition
  modelValue: any
  errors?: string[]
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: any): void
}>()

const modelValue = computed({
  get: () => props.modelValue,
  set: (value) => emit('update:modelValue', value)
})

const fieldComponents = {
  Text: TextField,
  RichText: RichTextField,
  Number: NumberField,
  Image: ImageField,
  Relation: RelationField,
  JSON: JsonField,
  Boolean: BooleanField,
  Date: DateField
}

const fieldComponent = computed(() => {
  return fieldComponents[props.field.type] || TextField
})
</script>
