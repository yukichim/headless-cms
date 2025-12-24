<template>
  <div class="admin">
    <h1>Admin Panel</h1>
    <p>Welcome to the admin panel. Here you can manage the application settings and user accounts.</p>
    <p class="admin">{{ moji }}</p>
    <p>{{ chigaumoji }}</p>
  </div>
</template>

<script>
export default {
  data() {
    return {
      moji: '👩‍💻',
      chigaumoji: '👨‍💻👨‍💻'
    }
  }
}
</script>

<style>
.admin {
  border: grey solid 1px;
}
</style>
