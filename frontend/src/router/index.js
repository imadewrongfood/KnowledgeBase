import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue')
  },
  {
    path: '/',
    name: 'Dashboard',
    component: () => import('../views/Dashboard.vue'),
    // 后面这里会嵌套子路由 (children)，比如 /knowledge/list
    redirect: '/knowledge/list', // 自动重定向到知识列表
    children: [
      {
        path: 'knowledge/list', // 注意：子路由路径前面不要加 '/'
        name: 'KnowledgeList',
        component: () => import('../views/knowledge/List.vue')
      },
      {
        path: 'knowledge/editor',
        name: 'KnowledgeEditor',
        component: () => import('../views/knowledge/Editor.vue')
      },
      {
        path: 'knowledge/detail',
        name: 'KnowledgeDetail',
        component: () => import('../views/knowledge/Detail.vue')
      },
      //
      {
        path: 'category/manager',
        name: 'CategoryManager',
        component: () => import('../views/category/Manager.vue')
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 基础的路由守卫 (预留位置：以后用来检查用户是否登录)
router.beforeEach((to, from, next) => {
  next()
})

export default router