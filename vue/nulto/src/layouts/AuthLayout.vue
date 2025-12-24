<template>
  <div class="auth-layout">
    <div class="auth-container">
      <h1 class="auth-logo">Headless CMS</h1>
      <slot />
    </div>
  </div>
</template>

<style scoped>
.auth-layout {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
}

.auth-container {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

.auth-logo {
  text-align: center;
  color: #1a1a2e;
  margin-bottom: 2rem;
}
</style>
