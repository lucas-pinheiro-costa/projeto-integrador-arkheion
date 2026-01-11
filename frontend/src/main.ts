import '@fortawesome/fontawesome-free/css/all.min.css'
import 'bulma/css/bulma.min.css'
import './assets/tailwind.css'
import './assets/main.css'

import { createPinia } from 'pinia'
import { createApp } from 'vue'

import App from './App.vue'
import router from './router'
import vue3GoogleLogin from 'vue3-google-login'

import { library } from '@fortawesome/fontawesome-svg-core'
import { FontAwesomeIcon } from '@fortawesome/vue-fontawesome'
import { fas } from '@fortawesome/free-solid-svg-icons'
import { far } from '@fortawesome/free-regular-svg-icons'

// Adiciona todos os ícones solid à library
library.add(fas, far)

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

// Registrar FontAwesome globalmente
app.component('font-awesome-icon', FontAwesomeIcon)

app.mount('#app')
