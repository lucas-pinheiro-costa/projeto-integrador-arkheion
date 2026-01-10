import '@fortawesome/fontawesome-free/css/all.min.css'
import 'bulma/css/bulma.min.css'
import './assets/tailwind.css'
import './assets/main.css'

import { createPinia } from 'pinia'
import { createApp } from 'vue'

import App from './App.vue'
import router from './router'
import vue3GoogleLogin from 'vue3-google-login'

// 🌙 Detectar e aplicar tema do sistema automaticamente
const prefersDark = window.matchMedia('(prefers-color-scheme: dark)')

function applySystemTheme(e: MediaQueryList | MediaQueryListEvent) {
  document.documentElement.classList.toggle('dark', e.matches)
}

// Aplicar tema inicial
applySystemTheme(prefersDark)

// Escutar mudanças (se o usuário mudar o tema do sistema)
prefersDark.addEventListener('change', applySystemTheme)

const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(vue3GoogleLogin, {
  clientId: '275673449727-psjm101pfgjda3opri2pdt980ejunj8e.apps.googleusercontent.com',
})

app.mount('#app')
