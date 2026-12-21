<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { request } from '../../frontend/src/common/api/request'

const status = ref('正在检查后端模块状态…')

onMounted(async () => {
  try {
    status.value = await request<string>('/api/housekeeping/ping')
  } catch {
    status.value = '后端未启动或接口不可用'
  }
})
</script>

<template>
  <section>
    <h2>房间处理</h2>
    <p>负责人：刘泽阳。本页为模块骨架占位，业务页面在本模块 views/ 下继续添加。</p>
    <p>{{ status }}</p>
  </section>
</template>
