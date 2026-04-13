<template>
  <el-container class="layout-container">
    <el-aside width="220px" class="aside-menu">
      <div class="logo">
        <el-icon :size="24" color="#409EFC"><Monitor /></el-icon>
        <span>个人知识库</span>
      </div>

      <el-menu
        active-text-color="#409EFF"
        background-color="#304156"
        text-color="#bfcbd9"
        :default-active="$route.path"
        router
        class="menu-list"
      >
        <el-menu-item index="/knowledge/list">
          <el-icon><Document /></el-icon>
          <span>知识管理</span>
        </el-menu-item>
        <el-menu-item index="/category/manager">
          <el-icon><Folder /></el-icon>
          <span>分类管理</span>
        </el-menu-item>
      </el-menu>
    </el-aside>

    <el-container>
      <el-header class="header">
        <div class="header-left">
          <span>欢迎回来，Admin</span>
        </div>
        <div class="header-right">
          <el-button type="danger" plain size="small" @click="handleLogout">退出登录</el-button>
        </div>
      </el-header>

      <el-main class="main-content">
        <router-view></router-view>
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()

const handleLogout = () => {
  ElMessage.success('已退出登录')
  // TODO: 之后这里需要清除 Token
  router.push('/login')
}
</script>

<style scoped>
.layout-container {
  height: 100vh; /* 撑满整个屏幕高度 */
}

/* 侧边栏样式 */
.aside-menu {
  background-color: #304156;
  display: flex;
  flex-direction: column;
}

.logo {
  height: 60px;
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  font-weight: bold;
  gap: 10px;
  background-color: #2b3649;
}

.menu-list {
  border-right: none; /* 去除默认边框 */
}

/* 顶部栏样式 */
.header {
  background-color: #fff;
  box-shadow: 0 1px 4px rgba(0,21,41,0.08);
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
}

.header-left {
  font-size: 16px;
  color: #333;
}

/* 主体内容区样式 */
.main-content {
  background-color: #f0f2f5;
  padding: 20px;
}
</style>