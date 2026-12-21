<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { request } from '../../frontend/src/common/api/request'

const status = ref('正在检查后端模块状态…')

onMounted(async () => {
  try {
    status.value = await request<string>('/api/statistics-complaint/ping')
  } catch {
    status.value = '后端未启动或接口不可用'
  }
})
</script>

<template>
  <section>
    <h2>统计与投诉</h2>
    <p>负责人：詹天润。本页为模块骨架占位，业务页面在本模块 views/ 下继续添加。</p>
    <p>{{ status }}</p>
  </section>
</template>
