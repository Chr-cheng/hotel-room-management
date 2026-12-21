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
.sidebar {
  width: 216px; flex-shrink: 0;
  padding: 24px 14px;
  background: #1c2b26; color: #e8ece9;
}
.sidebar h1 {
  font-size: 17px; font-weight: 650; letter-spacing: 0.04em;
  margin: 0 8px 24px; padding-bottom: 16px;
  border-bottom: 1px solid #31463e;
}
.sidebar nav { display: flex; flex-direction: column; gap: 4px; }
.sidebar a {
  padding: 9px 12px; border-radius: 6px; color: #c3cec8;
  transition: background-color 120ms ease-out, color 120ms ease-out;
}
.sidebar a:hover { background: #26382f; color: #fff; }
.sidebar a.router-link-active { background: #2e4a3f; color: #fff; font-weight: 600; }
.main { flex: 1; padding: 28px 36px 48px; min-width: 0; }
@media (max-width: 760px) {
  .layout { flex-direction: column; }
  .sidebar { width: auto; padding: 16px; }
  .sidebar h1 { margin-bottom: 12px; padding-bottom: 10px; }
  .sidebar nav { flex-direction: row; flex-wrap: wrap; }
  .main { padding: 20px 16px 40px; }
  table { display: block; overflow-x: auto; }
}
</style>
