<template>
  <router-view></router-view>
</template>

<script setup>
// 目前不需要写逻辑
</script>

<style>
/* 简单的全局样式重置，去掉浏览器的默认边距 */
html, body, #app {
  margin: 0;
  padding: 0;
  height: 100%;
  font-family: 'Helvetica Neue', Helvetica, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', '微软雅黑', Arial, sans-serif;
}
</style>