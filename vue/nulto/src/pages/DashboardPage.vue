<template>
  <DefaultLayout>
    <h1>ダッシュボード</h1>
    <div class="dashboard-grid">
      <div class="dashboard-card">
        <h3>コンテンツ</h3>
        <p class="stat">{{ stats.contentCount }}</p>
        <RouterLink to="/contents">一覧を見る</RouterLink>
      </div>
      <div class="dashboard-card">
        <h3>スキーマ</h3>
        <p class="stat">{{ stats.schemaCount }}</p>
        <RouterLink to="/schemas">一覧を見る</RouterLink>
      </div>
      <div class="dashboard-card">
        <h3>公開済み</h3>
        <p class="stat">{{ stats.publishedCount }}</p>
      </div>
      <div class="dashboard-card">
        <h3>下書き</h3>
        <p class="stat">{{ stats.draftCount }}</p>
      </div>
    </div>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { DefaultLayout } from '@/layouts'

const stats = ref({
  contentCount: 0,
  schemaCount: 0,
  publishedCount: 0,
  draftCount: 0
})

onMounted(async () => {
  // TODO: Fetch actual stats from API
  stats.value = {
    contentCount: 24,
    schemaCount: 5,
    publishedCount: 18,
    draftCount: 6
  }
})
</script>

<style scoped>
.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin-top: 1.5rem;
}

.dashboard-card {
  background: #f8f9fa;
  padding: 1.5rem;
  border-radius: 8px;
  border: 1px solid #e9ecef;
}

.dashboard-card h3 {
  margin: 0 0 0.5rem 0;
  color: #666;
  font-size: 0.875rem;
  text-transform: uppercase;
}

.stat {
  font-size: 2.5rem;
  font-weight: bold;
  color: #1a1a2e;
  margin: 0 0 0.5rem 0;
}

.dashboard-card a {
  color: #0066cc;
  text-decoration: none;
  font-size: 0.875rem;
}
</style>
