<template>
  <div class="knowledge-detail">
    <el-card shadow="never" class="detail-card">
      <template #header>
        <div class="card-header">
          <el-button icon="ArrowLeft" circle @click="goBack" style="margin-right: 15px;" />
          <h2 class="title">{{ detailData.title }}</h2>
        </div>
      </template>

      <div class="article-container" v-loading="loading">
        <div class="meta-info">
          <el-tag size="small" type="info" class="meta-item">分类: {{ detailData.category }}</el-tag>
          <el-tag size="small" type="success" class="meta-item">创建于: {{ detailData.createTime }}</el-tag>
          <span class="tags">
            <el-tag v-for="tag in detailData.tags" :key="tag" size="small" class="meta-item tag-item">
              {{ tag }}
            </el-tag>
          </span>
        </div>

        <el-divider />

        <div class="content-body" v-html="detailData.content"></div>

        <el-divider border-style="dashed" />

        <div class="attachments-area" v-if="detailData.attachments && detailData.attachments.length > 0">
          <h3>📎 关联文档附件</h3>
          <div class="attachment-list">
            <el-card
              v-for="(file, index) in detailData.attachments"
              :key="index"
              shadow="hover"
              class="file-card"
            >
              <div class="file-info">
                <el-icon :size="24" :color="getFileIconColor(file.type)"><Document /></el-icon>
                <span class="file-name">{{ file.name }}</span>
              </div>
              <el-button type="primary" link>下载 / 预览</el-button>
            </el-card>
          </div>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()
const loading = ref(true)

// 模拟详情数据
const detailData = ref({
  title: '',
  category: '',
  createTime: '',
  tags: [],
  content: '',
  attachments: []
})

// 根据文件类型给图标上色
const getFileIconColor = (type) => {
  const colorMap = { 'pdf': '#F56C6C', 'word': '#409EFF', 'image': '#67C23A' }
  return colorMap[type] || '#909399'
}

// 模拟向后端请求文章详情
onMounted(() => {
  const id = route.query.id
  console.log('正在获取知识ID:', id, '的详情')

  // 模拟网络延迟
  setTimeout(() => {
    detailData.value = {
      title: 'Vue3 组合式 API 核心原理解析',
      category: '前端开发',
      createTime: '2026-03-10 10:00:00',
      tags: ['Vue3', '前端', '学习笔记'],
      // 模拟富文本内容（文字 + 图片）
      content: `
        <p style="line-height: 1.8; font-size: 16px;">
          组合式 API (Composition API) 是一系列 API 的集合，使我们可以使用函数而不是声明选项的方式书写 Vue 组件。
          它是一个概括性的术语，涵盖了以下方面的 API：
        </p>
        <ul style="line-height: 1.8; font-size: 16px;">
          <li><strong>响应式 API：</strong> 例如 ref() 和 reactive()。</li>
          <li><strong>生命周期钩子：</strong> 例如 onMounted() 和 onUnmounted()。</li>
        </ul>
        <p style="text-align: center; margin-top: 20px;">
          <img src="https://vuejs.org/images/logo.png" alt="Vue Logo" style="width: 150px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.1);" />
          <br><span style="font-size: 12px; color: #999;">图1：Vue 官方 Logo</span>
        </p>
      `,
      // 模拟关联的文档文件
      attachments: [
        { name: 'Vue3官方中文文档.pdf', type: 'pdf' },
        { name: '学习心得总结.docx', type: 'word' }
      ]
    }
    loading.value = false
  }, 600)
})

const goBack = () => {
  router.push('/knowledge/list')
}
</script>

<style scoped>
.knowledge-detail {
  width: 100%;
}
.detail-card {
  min-height: calc(100vh - 100px);
}
.card-header {
  display: flex;
  align-items: center;
}
.title {
  margin: 0;
  font-size: 22px;
  color: #303133;
}
.article-container {
  padding: 10px 20px;
}
.meta-info {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 20px;
}
.tag-item {
  margin-right: 5px;
}
.content-body {
  min-height: 200px;
  color: #333;
}
/* 深度作用选择器：确保 v-html 里的图片不超出容器宽度 */
.content-body :deep(img) {
  max-width: 100%;
  height: auto;
}
.attachments-area h3 {
  font-size: 16px;
  color: #606266;
  margin-bottom: 15px;
}
.attachment-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.file-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
/* 使用 :deep 穿透 el-card 的默认 padding */
.file-card :deep(.el-card__body) {
  width: 100%;
  padding: 15px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.file-info {
  display: flex;
  align-items: center;
  gap: 10px;
}
.file-name {
  font-size: 14px;
  color: #303133;
}
</style>