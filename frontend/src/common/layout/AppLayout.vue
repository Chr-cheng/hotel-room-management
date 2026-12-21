<script setup lang="ts">
import { RouterLink, RouterView } from 'vue-router'
</script>

<template>
  <div class="layout">
    <aside class="sidebar">
      <h1>宾馆客房管理系统</h1>
      <nav>
        <RouterLink to="/basic-data">基础数据</RouterLink>
        <RouterLink to="/reservation">客房预定</RouterLink>
        <RouterLink to="/front-desk">前台管理</RouterLink>
        <RouterLink to="/housekeeping">房间处理</RouterLink>
        <RouterLink to="/pricing-query">房价与查询</RouterLink>
        <RouterLink to="/statistics-complaint">统计与投诉</RouterLink>
      </nav>
    </aside>
    <main class="main">
      <RouterView />
    </main>
  </div>
</template>

<style scoped>
.layout { display: flex; min-height: 100vh; }
.sidebar { width: 220px; padding: 20px 16px; background: #111827; color: #f9fafb; }
.sidebar h1 { font-size: 18px; margin: 0 0 20px; }
.sidebar nav { display: flex; flex-direction: column; gap: 8px; }
.sidebar a { padding: 8px 10px; border-radius: 6px; }
.sidebar a.router-link-active { background: #374151; }
.main { flex: 1; padding: 24px; }
</style>
