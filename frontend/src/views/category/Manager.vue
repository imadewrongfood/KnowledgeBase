<template>
  <div class="category-manager">
    <el-row :gutter="20">
      <el-col :span="8">
        <el-card shadow="never" class="tree-card">
          <template #header>
            <div class="card-header">
              <span>文件夹分类目录</span>
              <el-button type="primary" size="small" icon="Plus" @click="handleAddRoot">新建根分类</el-button>
            </div>
          </template>

          <el-tree
            :data="treeData"
            node-key="id"
            default-expand-all
            :expand-on-click-node="false"
            highlight-current
            class="folder-tree"
            @node-click="handleNodeClick"
          >
            <template #default="{ node, data }">
              <div class="custom-tree-node">
                <div class="node-label">
                  <el-icon><Folder /></el-icon>
                  <span style="margin-left: 8px">{{ node.label }}</span>
                </div>
                <div class="node-actions">
                  <el-button type="primary" link icon="Plus" @click.stop="appendNode(data)" title="添加子分类" />
                  <el-button type="warning" link icon="Edit" @click.stop="editNode(data)" title="编辑名称" />
                  <el-button type="danger" link icon="Delete" @click.stop="removeNode(node, data)" title="删除分类" />
                </div>
              </div>
            </template>
          </el-tree>
        </el-card>
      </el-col>

      <el-col :span="16">
        <el-card shadow="never" class="detail-card">
          <template #header>
            <div class="card-header">
              <span>{{ currentCategory ? `[${currentCategory.label}] 文件夹内容` : '分类详情说明' }}</span>
            </div>
          </template>

          <el-empty v-if="!currentCategory" description="请点击左侧文件夹查看内部知识" />

          <el-empty v-else-if="filteredList.length === 0" description="该文件夹下暂无知识内容" />

          <el-table v-else :data="filteredList" border stripe style="width: 100%">
            <el-table-column prop="title" label="知识标题" min-width="200" show-overflow-tooltip />
            <el-table-column prop="createTime" label="创建时间" width="180" />
            <el-table-column label="操作" width="100">
              <template #default="scope">
                <el-button size="small" link type="primary" @click="goToDetail(scope.row)">查看</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'

const router = useRouter()

// 模拟的分类树数据 (注意把 人工智能 改成了 AI 技术，为了和测试数据对应)
const treeData = ref([
  {
    id: 1,
    label: '我的知识库',
    children: [
      { id: 2, label: '前端开发' },
      { id: 3, label: '后端开发' },
      { id: 4, label: 'AI 技术' }
    ]
  },
  {
    id: 5,
    label: '日常工作',
    children: [
      { id: 6, label: '会议纪要' },
      { id: 7, label: '周报总结' }
    ]
  }
])

// --- 新增：知识列表联动逻辑 ---

// 模拟的全部知识数据（以后由后端提供全量或分页数据）
const allKnowledgeData = ref([
  {
    id: 1,
    title: 'Vue3 组合式 API 核心原理解析',
    category: '前端开发',
    createTime: '2026-03-10 10:00:00'
  },
  {
    id: 2,
    title: '大模型 Prompt 提示词编写指南',
    category: 'AI 技术',
    createTime: '2026-03-09 15:30:00'
  }
])

// 当前选中的分类节点
const currentCategory = ref(null)

// 树节点点击事件
const handleNodeClick = (data) => {
  currentCategory.value = data
}

// 计算属性：根据当前选中的文件夹名称，过滤出对应的知识列表
const filteredList = computed(() => {
  if (!currentCategory.value) return []
  // 匹配 category 字段与当前文件夹的 label
  return allKnowledgeData.value.filter(item => item.category === currentCategory.value.label)
})

// 右侧表格的查看按钮跳转
const goToDetail = (row) => {
  router.push({
    path: '/knowledge/detail',
    query: { id: row.id }
  })
}

// --- 以下为原有的树节点增删改逻辑 ---

let idCounter = 100

const handleAddRoot = () => {
  ElMessageBox.prompt('请输入新的根分类名称', '新建根分类', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
  }).then(({ value }) => {
    treeData.value.push({ id: idCounter++, label: value, children: [] })
    ElMessage.success(`创建分类 "${value}" 成功`)
  }).catch(() => {})
}

const appendNode = (data) => {
  ElMessageBox.prompt(`在 [${data.label}] 下新建子分类`, '添加子分类', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
  }).then(({ value }) => {
    if (!data.children) data.children = []
    data.children.push({ id: idCounter++, label: value, children: [] })
    ElMessage.success('添加子分类成功')
  }).catch(() => {})
}

const editNode = (data) => {
  ElMessageBox.prompt('修改分类名称', '编辑分类', {
    confirmButtonText: '保存',
    cancelButtonText: '取消',
    inputValue: data.label
  }).then(({ value }) => {
    data.label = value
    ElMessage.success('修改成功')
  }).catch(() => {})
}

const removeNode = (node, data) => {
  ElMessageBox.confirm(`确定要删除分类 "${data.label}" 吗？`, '警告', {
    confirmButtonText: '确定删除',
    cancelButtonText: '取消',
    type: 'warning',
  }).then(() => {
    const parent = node.parent
    const children = parent.data.children || parent.data
    const index = children.findIndex((d) => d.id === data.id)
    children.splice(index, 1)

    // 如果删除的正是当前正在查看的分类，清空右侧状态
    if (currentCategory.value && currentCategory.value.id === data.id) {
      currentCategory.value = null
    }
    ElMessage.success('删除成功')
  }).catch(() => {})
}
</script>

<style scoped>
.category-manager {
  width: 100%;
}
.tree-card, .detail-card {
  min-height: calc(100vh - 100px);
}
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: bold;
}

/* 树节点样式定制 */
.folder-tree {
  margin-top: 10px;
}
.custom-tree-node {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 14px;
  padding-right: 8px;
}
.node-label {
  display: flex;
  align-items: center;
}

/* 默认隐藏操作按钮，鼠标悬浮时才显示 */
.node-actions {
  display: none;
}
.el-tree-node__content:hover .node-actions {
  display: block;
}
</style>