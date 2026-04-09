import { createApp } from 'vue'
import ELementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import './style.css'
import App from './App.vue'

const app = createApp(App)
app.use(ELementPlus)
app.mount('#app')
