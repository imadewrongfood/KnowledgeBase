<template>
  <div class="knowledge-list">
    <el-card shadow="never" class="list-card">
      <div class="operation-bar">
        <div class="search-area">
          <el-input
            v-model="searchKeyword"
            placeholder="搜索标题、内容或标签..."
            clearable
            class="search-input"
            @keyup.enter="handleSearch"
          >
            <template #append>
              <el-button icon="Search" @click="handleSearch" />
            </template>
          </el-input>
        </div>

        <div class="button-area">
          <el-button type="primary" icon="Plus" @click="handleAdd">新增知识</el-button>
          <el-button type="success" icon="Upload">文档上传</el-button>
        </div>
      </div>

      <el-table :data="tableData" border stripe style="width: 100%" v-loading="loading">
        <el-table-column prop="title" label="标题" min-width="200" show-overflow-tooltip />
        <el-table-column prop="category" label="所属分类" width="150" />

        <el-table-column label="标签" width="200">
          <template #default="scope">
            <el-tag
              v-for="tag in scope.row.tags"
              :key="tag"
              size="small"
              class="mx-1"
              style="margin-right: 5px;"
            >
              {{ tag }}
            </el-tag>
          </template>
        </el-table-column>

        <el-table-column prop="createTime" label="创建时间" width="180" />

        <el-table-column label="操作" width="200" fixed="right">
          <template #default="scope">
            <el-button size="small" link type="primary" @click="handleView(scope.row)">查看</el-button>
            <el-button size="small" link type="warning" @click="handleEdit(scope.row)">编辑</el-button>
            <el-button size="small" link type="danger" @click="handleDelete(scope.row, scope.$index)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <div class="pagination-wrapper">
        <el-pagination
          background
          layout="total, prev, pager, next"
          :total="total"
          :page-size="pageSize"
          v-model:current-page="currentPage"
        />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useRouter } from 'vue-router' // 1. 新增：引入路由钩子

const router = useRouter() // 2. 新增：获取路由实例，用于控制跳转
// 搜索和分页相关状态
const searchKeyword = ref('')
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(2)

// Mock 模拟数据 (等后端接口写好了，这里就替换成真实的 axios 请求)
const tableData = ref([
  {
    id: 1,
    title: 'Vue3 组合式 API 核心原理解析',
    category: '前端开发',
    tags: ['Vue3', '前端', '学习笔记'],
    createTime: '2026-03-10 10:00:00'
  },
  {
    id: 2,
    title: '大模型 Prompt 提示词编写指南',
    category: 'AI 技术',
    tags: ['AI', 'Prompt'],
    createTime: '2026-03-09 15:30:00'
  }
])

// 搜索方法
const handleSearch = () => {
  loading.value = true
  // 模拟请求延迟
  setTimeout(() => {
    ElMessage.success(`正在检索: ${searchKeyword.value || '全部内容'}`)
    loading.value = false
  }, 500)
}

// 新增按钮点击
const handleAdd = () => {
  router.push('/knowledge/editor') // 3. 修改：点击后跳转到编辑页
}

// 点击编辑按钮
const handleEdit = (row) => {
  // row 包含了你点击的那一行的数据（比如 row.id, row.title）
  // 我们跳转到编辑页，顺便把这条知识的 id 通过地址栏传过去 (类似 /knowledge/editor?id=1)
  router.push({
    path: '/knowledge/editor',
    query: { id: row.id }
  })
}
// 点击查看按钮
const handleView = (row) => {
  router.push({
    path: '/knowledge/detail',
    query: { id: row.id }
  })
}

// 点击删除按钮
const handleDelete = (row, index) => {
  // 弹出二次确认框，防止用户手滑
  ElMessageBox.confirm(
    `确定要永久删除知识【${row.title}】吗？该操作不可恢复！`,
    '删除警告',
    {
      confirmButtonText: '确定删除',
      cancelButtonText: '取消',
      type: 'warning',
    }
  ).then(() => {
    // 1. 如果用户点击了“确定”，我们先在前端把这条数据从列表中移除（模拟删除）
    tableData.value.splice(index, 1)

    // 2. 弹出成功提示
    ElMessage.success('删除成功！')

    // TODO: 以后这里要换成真实的后端 Axios 删除接口请求
  }).catch(() => {
    // 如果用户点击了“取消”，啥也不干，只给个提示
    ElMessage.info('已取消删除')
  })
}
</script>

<style scoped>
.knowledge-list {
  width: 100%;
}

.list-card {
  min-height: calc(100vh - 100px);
}

.operation-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.search-input {
  width: 350px;
}

.pagination-wrapper {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>