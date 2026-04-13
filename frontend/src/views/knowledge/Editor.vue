<template>
  <div class="knowledge-editor">
    <el-card shadow="never" class="editor-card">
      <template #header>
        <div class="card-header">
          <div class="left-title">
            <el-button icon="ArrowLeft" circle @click="goBack" style="margin-right: 15px;" />
            <h2>{{ isEdit ? '编辑知识内容' : '新增知识内容' }}</h2>
          </div>
          <div class="right-actions">
            <el-button @click="goBack">取消</el-button>
            <el-button type="primary" icon="Check" @click="handleSave">保存入库</el-button>
          </div>
        </div>
      </template>

      <el-form :model="formData" label-width="80px" class="editor-form">
        <el-row :gutter="20">
          <el-col :span="16">
            <el-form-item label="文章标题" prop="title">
              <el-input v-model="formData.title" placeholder="请输入知识标题，建议简明扼要..." size="large" />
            </el-form-item>
          </el-col>

          <el-col :span="8">
            <el-form-item label="所属分类" prop="category">
              <el-select v-model="formData.category" placeholder="请选择存放文件夹" style="width: 100%" size="large">
                <el-option label="前端开发" value="frontend" />
                <el-option label="后端开发" value="backend" />
                <el-option label="AI 技术" value="ai" />
                <el-option label="日常笔记" value="notes" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="知识标签">
  <div class="tags-container">
    <el-tag
      v-for="tag in formData.tags"
      :key="tag"
      closable
      :disable-transitions="false"
      @close="handleCloseTag(tag)"
      size="large"
      class="mx-1"
      style="margin-right: 10px;"
    >
      {{ tag }}
    </el-tag>

    <el-input
      v-if="inputVisible"
      ref="InputRef"
      v-model="inputValue"
      class="tag-input"
      size="small"
      @keyup.enter="handleInputConfirm"
      @blur="handleInputConfirm"
      style="width: 100px;"
    />
    <el-button v-else class="button-new-tag" size="small" @click="showInput">
      + 添加标签
    </el-button>
  </div>
</el-form-item>

<el-form-item label="附件文档">
  <el-upload
    class="upload-demo"
    action="#"
    :auto-upload="false"
    :on-change="handleAttachmentChange"
    :on-remove="handleAttachmentRemove"
    :file-list="formData.attachments"
    accept=".pdf,.doc,.docx,.txt"
    multiple
    style="width: 100%;"
  >
    <el-button type="primary" plain icon="Upload">点击选择附件</el-button>
    <template #tip>
      <div class="el-upload__tip" style="color: #909399;">
        支持 PDF、Word、TXT 等格式文件，单个文件建议不超过 20MB
      </div>
    </template>
  </el-upload>
</el-form-item>



        <el-form-item label="正文内容" class="content-item">
          <el-input
            v-model="formData.content"
            type="textarea"
            :rows="18"
            placeholder="请在此输入知识正文内容，或者将外部文本粘贴至此..."
          />
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, nextTick } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const route = useRoute()
const isEdit = ref(false)

// 表单数据 (新增了 attachments)
const formData = reactive({
  title: '',
  category: '',
  tags: ['Vue3', '学习'],
  content: '',
  attachments: [] // 用于存储附件列表
})

// 核心逻辑：判断是编辑还是新增
if (route.query.id) {
  isEdit.value = true
  console.log('检测到编辑模式，当前编辑的文档ID是:', route.query.id)

  // 模拟从后端获取到了这篇文章的详情，包含它原有的附件
  // 这样你在编辑页就能看到之前传过的文件了，并且可以点 X 删除它们
  formData.title = 'Vue3 组合式 API 核心原理解析'
  formData.category = '前端开发'
  formData.tags = ['Vue3', '前端', '学习笔记']
  formData.content = '组合式 API (Composition API) 是一系列 API 的集合...'
  formData.attachments = [
    { name: 'Vue3官方中文文档.pdf', url: '#' }, // el-upload 需要 name 属性来展示文件名
    { name: '学习心得总结.docx', url: '#' }
  ]
}

// --- 新增：附件处理逻辑 ---

// 当用户选择了新文件，或者删除了文件时触发
const handleAttachmentChange = (uploadFile, uploadFiles) => {
  // 目前是纯前端模拟，我们把文件列表存到 formData 里
  // 以后对接后端时，这里可能需要调用上传接口
  formData.attachments = uploadFiles
}

const handleAttachmentRemove = (uploadFile, uploadFiles) => {
  formData.attachments = uploadFiles
  ElMessage.info(`已移除附件: ${uploadFile.name}`)
}

// --- 以下为原有的标签和保存逻辑 (保持不变) ---
const inputValue = ref('')
const inputVisible = ref(false)
const InputRef = ref(null)

const handleCloseTag = (tag) => {
  formData.tags.splice(formData.tags.indexOf(tag), 1)
}

const showInput = () => {
  inputVisible.value = true
  nextTick(() => { InputRef.value.focus() })
}

const handleInputConfirm = () => {
  if (inputValue.value) {
    formData.tags.push(inputValue.value)
  }
  inputVisible.value = false
  inputValue.value = ''
}

const goBack = () => {
  router.push('/knowledge/list')
}

const handleSave = () => {
  if (!formData.title || !formData.content) {
    ElMessage.warning('标题和正文内容不能为空哦！')
    return
  }
  console.log('准备提交给后端的数据:', formData) // 按 F12 打开控制台可以看看提交的数据结构
  ElMessage.success('保存成功！(模拟请求)')
  setTimeout(() => {
    router.push('/knowledge/list')
  }, 1000)
}
</script>

<style scoped>
.knowledge-editor {
  width: 100%;
}
.editor-card {
  min-height: calc(100vh - 100px);
}
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.left-title {
  display: flex;
  align-items: center;
}
.left-title h2 {
  margin: 0;
  font-size: 18px;
}
.tags-container {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
}
</style>