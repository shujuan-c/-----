<template>
  <div class="container">
    <h2>全功能管理后台</h2>

    <div v-if="!token" class="login-box">
      <el-input v-model="username" placeholder="账号" class="mb-2" />
      <el-input v-model="password" placeholder="密码" type="password" class="mb-2" />
      <el-button type="primary" @click="login">登录</el-button>
    </div>

    <div v-else class="main-box">
      <el-button type="success" @click="openAdd()" class="mb-3">新增</el-button>

      <el-table :data="tableData" border style="margin-bottom:20px">
        <el-table-column label="ID" prop="id" />
        <el-table-column label="标题" prop="title" />
        <el-table-column label="内容" prop="content" />
        <el-table-column label="操作">
          <template #default="scope">
            <el-button size="small" type="primary" @click="openEdit(scope.row)">编辑</el-button>
            <el-button size="small" type="danger" @click="delItem(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 弹窗 -->
      <el-dialog v-model="dialogVisible" title="表单">
        <el-input v-model="form.title" placeholder="标题" class="mb-2" />
        <el-input v-model="form.content" placeholder="内容" type="textarea" />
        <template #footer>
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="save">确定</el-button>
        </template>
      </el-dialog>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'
import { ElMessage } from 'element-plus'

const username = ref('admin')
const password = ref('123456')
const token = ref('')
const tableData = ref([])

// 弹窗
const dialogVisible = ref(false)
const form = ref({ id: 0, title: '', content: '' })
const isEdit = ref(false)

// 登录
const login = async () => {
  try {
    const res = await axios.post('http://127.0.0.1:5000/api/login', {
      username: username.value,
      password: password.value
    })
    token.value = res.data.token
    ElMessage.success('登录成功')
    getList()
  } catch (e) {
    ElMessage.error('登录失败')
  }
}

// 获取列表
const getList = async () => {
  const res = await axios.get('http://127.0.0.1:5000/api/list', {
    headers: { Authorization: 'Bearer ' + token.value }
  })
  tableData.value = res.data
}

// 打开新增
const openAdd = () => {
  isEdit.value = false
  form.value = { id: 0, title: '', content: '' }
  dialogVisible.value = true
}

// 打开编辑
const openEdit = (row) => {
  isEdit.value = true
  form.value = { ...row }
  dialogVisible.value = true
}

// 保存
const save = async () => {
  const url = isEdit.value ? '/api/edit' : '/api/add'
  await axios.post('http://127.0.0.1:5000' + url, form.value, {
    headers: { Authorization: 'Bearer ' + token.value }
  })
  ElMessage.success('保存成功')
  dialogVisible.value = false
  getList()
}

// 删除
const delItem = async (id) => {
  await axios.get('http://127.0.0.1:5000/api/del/' + id, {
    headers: { Authorization: 'Bearer ' + token.value }
  })
  ElMessage.success('删除成功')
  getList()
}
</script>

<style>
.container { padding: 30px; max-width: 900px; margin: 0 auto; }
.login-box { display: flex; flex-direction: column; gap: 12px; margin-top: 30px; }
</style>