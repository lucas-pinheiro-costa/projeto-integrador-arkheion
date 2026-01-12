<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth.store'

// Componentes UI
import AppButton from '@/components/shared/AppButton.vue'
import { Separator } from '@/components/ui/separator'
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from '@/components/ui/sheet'

// Nosso componente UserMenu (Desktop)
import UserMenu from '@/components/shared/utils/UserMenu.vue'

// Assets
import logomarca from '@/assets/logomarca.svg'
import logomarcaEscuro from '@/assets/logomarca_escuro.svg'

// Props e Emits
defineProps<{ isLoggedIn: boolean }>()
const emit = defineEmits(['logout', 'userUpdated', 'openAuthModal'])

const authStore = useAuthStore()
const route = useRoute()
const router = useRouter()
const mobileMenuOpen = ref(false)
const isDark = ref(false)

// --- Lógica do Nome do Usuário (Para o Mobile) ---
const nomeUsuario = computed(() => {
  const { first_name, last_name, username } = authStore.user || {}
  return [first_name, last_name].filter(Boolean).join(' ') || username || 'Viajante'
})

const emailUsuario = computed(() => authStore.user?.email || '')

// Observar mudanças de tema
let observer: MutationObserver | null = null

onMounted(() => {
  isDark.value = document.documentElement.classList.contains('dark')
  observer = new MutationObserver(() => {
    isDark.value = document.documentElement.classList.contains('dark')
  })
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] })
})

onUnmounted(() => observer?.disconnect())

const currentLogo = computed(() => isDark.value ? logomarcaEscuro : logomarca)
const isActive = (path: string) => route.path === path
const closeMobileMenu = () => { mobileMenuOpen.value = false }

// Função para ir ao perfil pelo mobile
function irParaPerfil() {
  closeMobileMenu()
  emit('userUpdated')
  router.push('/perfil')
}
</script>

<template>
  <header
    class="sticky top-0 z-50 w-full border-b border-border backdrop-blur transition-colors duration-300 pr-[var(--removed-body-scroll-bar-size)]"
    :class="isDark ? 'bg-wine-red/95' : 'bg-light-pink/95'"
  >
    <div class="container mx-auto px-4">
      <div class="flex h-16 items-center justify-between">

        <RouterLink to="/" class="hover:opacity-80 transition-opacity">
          <img :src="currentLogo" alt="Arkheion" class="h-8" />
        </RouterLink>

        <nav v-if="isLoggedIn" class="hidden md:flex items-center gap-1">
          <RouterLink
            v-for="link in [{ to: '/personagens', label: 'Meus Personagens' }, { to: '/homebrew', label: 'Minhas Homebrews' }]"
            :key="link.to"
            :to="link.to"
            class="px-4 py-2 rounded-md text-sm font-medium transition-colors"
            :class="isActive(link.to) ? 'bg-primary/10 text-primary' : 'text-muted-foreground hover:text-foreground hover:bg-accent/50'"
          >
            <font-awesome-icon :icon="['fas', link.to === '/personagens' ? 'users' : 'flask']" class="w-4 opacity-70" />
            {{ link.label }}
          </RouterLink>
        </nav>

        <div class="hidden md:flex items-center gap-2">
          <UserMenu
            @logout="emit('logout')"
            @userUpdated="emit('userUpdated')"
            @openAuthModal="emit('openAuthModal')"
          />
        </div>

        <Sheet v-model:open="mobileMenuOpen">
          <SheetTrigger as-child>
            <AppButton variant="ghost" size="icon" class="md:hidden text-foreground">
              <template #icon-left>
                <font-awesome-icon :icon="['fas', 'bars']" class="text-xl" />
              </template>
            </AppButton>
          </SheetTrigger>

          <SheetContent side="right" class="w-72 flex flex-col h-full">
            <SheetHeader>
              <SheetTitle class="text-left">
                <img :src="currentLogo" alt="Arkheion" class="h-6" />
              </SheetTitle>
            </SheetHeader>

            <div class="flex flex-col gap-6 mt-6 h-full">

              <AppButton v-if="!isLoggedIn" @click="emit('openAuthModal'); closeMobileMenu()" class="w-full gap-2" size="lg">
                <template #icon-left>
                  <font-awesome-icon :icon="['fas', 'right-to-bracket']" />
                </template>
                Entrar
              </AppButton>

              <nav v-if="isLoggedIn" class="flex flex-col gap-1">
                <RouterLink
                  to="/personagens"
                  @click="closeMobileMenu"
                  class="px-3 py-3 rounded-lg text-sm font-medium transition-colors flex items-center gap-3 text-foreground"
                  :class="isActive('/personagens') ? 'bg-primary/10' : 'hover:bg-accent'"
                >
                  <font-awesome-icon :icon="['fas', 'users']" class="w-4 opacity-70" />
                  Meus Personagens
                </RouterLink>

                <RouterLink
                  to="/homebrew"
                  @click="closeMobileMenu"
                  class="px-3 py-3 rounded-lg text-sm font-medium transition-colors flex items-center gap-3 text-foreground"
                  :class="isActive('/homebrew') ? 'bg-primary/10' : 'hover:bg-accent'"
                >
                  <font-awesome-icon :icon="['fas', 'flask']" class="w-4 opacity-70" />
                  Minhas Homebrews
                </RouterLink>
              </nav>

              <div v-if="isLoggedIn" class="mt-auto mb-6">
                <Separator class="mb-6" />

                <div class="flex flex-col gap-4">

                  <div class="px-2 flex items-center gap-3 mb-2">
                    <div class="h-10 w-10 rounded-full bg-primary/10 flex items-center justify-center text-primary font-bold border border-primary/20">
                      <font-awesome-icon :icon="['fas', 'user']" />
                    </div>
                    <div class="overflow-hidden">
                      <p class="font-bold text-sm truncate">{{ nomeUsuario }}</p>
                      <p class="text-xs text-muted-foreground truncate">{{ emailUsuario }}</p>
                    </div>
                  </div>

                  <div class="grid gap-2">
                    <AppButton variant="tertiary" class="w-full justify-start gap-2" @click="irParaPerfil">
                      <template #icon-left>
                        <font-awesome-icon :icon="['fas', 'user']" />
                      </template>
                      Ver Perfil
                    </AppButton>
                    <AppButton variant="ghost" class="w-full justify-start gap-2 text-destructive hover:text-destructive hover:bg-destructive/10" @click="emit('logout'); closeMobileMenu()">
                      <template #icon-left>
                        <font-awesome-icon :icon="['fas', 'right-from-bracket']" />
                      </template>
                      Sair
                    </AppButton>
                  </div>
                </div>
              </div>
            </div>
          </SheetContent>
        </Sheet>

      </div>
    </div>
  </header>
</template>
