<template>
  <div class="default-layout">
    <header class="layout-header">
      <div class="header-content">
        <h1 class="logo">Headless CMS</h1>
        <nav class="main-nav">
          <RouterLink to="/">ダッシュボード</RouterLink>
          <RouterLink to="/schemas">スキーマ</RouterLink>
          <RouterLink to="/contents">コンテンツ</RouterLink>
        </nav>
        <div class="user-menu">
          <span v-if="currentUser">{{ currentUser.email }}</span>
          <button v-if="isAuthenticated" @click="logout">ログアウト</button>
          <RouterLink v-else to="/login">ログイン</RouterLink>
        </div>
      </div>
    </header>
    
    <aside class="layout-sidebar">
      <slot name="sidebar" />
    </aside>
    
    <main class="layout-main">
      <slot />
    </main>
    
    <NotificationContainer />
  </div>
</template>

<script setup lang="ts">
import { RouterLink } from 'vue-router'
import { useAuth } from '@/composables/useAuth'
import NotificationContainer from '@/components/NotificationContainer.vue'

const { isAuthenticated, currentUser, logout } = useAuth()
</script>

<style scoped>
.default-layout {
  display: grid;
  grid-template-areas:
    "header header"
    "sidebar main";
  grid-template-columns: 250px 1fr;
  grid-template-rows: 60px 1fr;
  min-height: 100vh;
}

.layout-header {
  grid-area: header;
  background: #1a1a2e;
  color: white;
  padding: 0 1rem;
}

.header-content {
  display: flex;
  align-items: center;
  height: 100%;
  gap: 2rem;
}

.logo {
  font-size: 1.25rem;
  margin: 0;
}

.main-nav {
  display: flex;
  gap: 1rem;
}

.main-nav a {
  color: #ccc;
  text-decoration: none;
}

.main-nav a.router-link-active {
  color: white;
}

.user-menu {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: 1rem;
}

.layout-sidebar {
  grid-area: sidebar;
  background: #f5f5f5;
  padding: 1rem;
  border-right: 1px solid #ddd;
}

.layout-main {
  grid-area: main;
  padding: 1.5rem;
  background: white;
}
</style>
