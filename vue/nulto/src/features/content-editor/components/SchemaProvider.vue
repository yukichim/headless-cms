<template>
  <slot />
</template>

<script setup lang="ts">
import { provide, toRef } from 'vue'
import type { Schema } from '@/stores/schema'

const props = defineProps<{
  schema: Schema | null
}>()

// Provide schema to all child components
provide('schema', toRef(props, 'schema'))
</script>
