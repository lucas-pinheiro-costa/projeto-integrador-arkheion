<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import { Button } from '@/components/ui/button'
import { Separator } from '@/components/ui/separator'
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from '@/components/ui/sheet'
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuLabel, DropdownMenuSeparator, DropdownMenuTrigger } from '@/components/ui/dropdown-menu'
import { useAuthStore } from '@/stores/auth.store'

import logomarca from '@/assets/logomarca.svg'
import logomarcaEscuro from '@/assets/logomarca_escuro.svg'

defineProps<{ isLoggedIn: boolean }>()
const emit = defineEmits(['logout', 'userUpdated', 'openAuthModal'])

const authStore = useAuthStore()
const route = useRoute()
const mobileMenuOpen = ref(false)
const isDark = ref(false)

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
const nomeUsuario = computed(() => {
  const { first_name, last_name, username } = authStore.user || {}
  return [first_name, last_name].filter(Boolean).join(' ') || username || 'Usuário'
})

const isActive = (path: string) => route.path === path
const closeMobileMenu = () => { mobileMenuOpen.value = false }
</script>

<template>
  <header
    class="sticky top-0 z-40 w-full border-b border-border backdrop-blur"
    :class="isDark ? 'header-bg-dark' : 'header-bg-light'"
  >
    <div class="container mx-auto px-4">
      <div class="flex h-16 items-center justify-between">

        <!-- Logo -->
        <RouterLink to="/" class="hover:opacity-80 transition-opacity">
          <img :src="currentLogo" alt="Arkheion" class="h-8" />
        </RouterLink>

        <!-- Nav Desktop -->
        <nav v-if="isLoggedIn" class="hidden md:flex items-center gap-1">
          <RouterLink
            v-for="link in [{ to: '/homebrew', label: 'Homebrew' }, { to: '/personagens', label: 'Personagens' }]"
            :key="link.to"
            :to="link.to"
            class="px-4 py-2 rounded-md text-sm font-medium transition-colors"
            :class="isActive(link.to) ? 'bg-primary/10 text-primary' : 'text-muted-foreground hover:text-foreground hover:bg-accent'"
          >
            {{ link.label }}
          </RouterLink>
        </nav>

        <!-- Desktop Actions -->
        <div class="hidden md:flex items-center gap-2">
          <DropdownMenu v-if="isLoggedIn">
            <DropdownMenuTrigger as-child>
              <Button variant="ghost" class="gap-2">
                {{ nomeUsuario }}
                <font-awesome-icon :icon="['fas', 'chevron-down']" class="text-xs" />
              </Button>
            </DropdownMenuTrigger>
            <DropdownMenuContent align="end" class="w-48">
              <DropdownMenuLabel>Minha Conta</DropdownMenuLabel>
              <DropdownMenuSeparator />
              <DropdownMenuItem @click="emit('userUpdated')" class="gap-2">
                <font-awesome-icon :icon="['fas', 'user']" />
                Editar Perfil
              </DropdownMenuItem>
              <DropdownMenuSeparator />
              <DropdownMenuItem @click="emit('logout')" class="text-destructive gap-2">
                <font-awesome-icon :icon="['fas', 'right-from-bracket']" />
                Sair
              </DropdownMenuItem>
            </DropdownMenuContent>
          </DropdownMenu>
          <Button v-else @click="emit('openAuthModal')">
            <font-awesome-icon icon="fa-solid fa-right-to-bracket" />
            Entrar
          </Button>
        </div>

        <!-- Mobile Menu -->
        <Sheet v-model:open="mobileMenuOpen" class="md:hidden">
          <SheetTrigger as-child>
            <Button variant="ghost" size="icon" class="md:hidden">
              <font-awesome-icon :icon="['fas', 'bars']" class="text-xl" />
            </Button>
          </SheetTrigger>

          <SheetContent side="right" class="w-72">
            <SheetHeader>
              <SheetTitle class="text-left">
                <img :src="currentLogo" alt="Arkheion" class="h-6" />
              </SheetTitle>
            </SheetHeader>

            <div class="flex flex-col gap-4 mt-6">
              <nav v-if="isLoggedIn" class="flex flex-col gap-1">
                <RouterLink
                  to="/homebrew"
                  @click="closeMobileMenu"
                  class="px-3 py-3 rounded-lg text-sm font-medium transition-colors"
                  :class="isActive('/homebrew') ? 'bg-primary/10 text-primary' : 'hover:bg-accent'"
                >
                  Homebrew
                </RouterLink>
                <RouterLink
                  to="/personagens"
                  @click="closeMobileMenu"
                  class="px-3 py-3 rounded-lg text-sm font-medium transition-colors"
                  :class="isActive('/personagens') ? 'bg-primary/10 text-primary' : 'hover:bg-accent'"
                >
                  Personagens
                </RouterLink>
              </nav>

              <Separator v-if="isLoggedIn" />

              <div class="flex flex-col gap-1">
                <template v-if="isLoggedIn">
                  <Button variant="ghost" class="justify-start gap-2" @click="emit('userUpdated'); closeMobileMenu()">
                    <font-awesome-icon :icon="['fas', 'user']" />
                    Editar Perfil
                  </Button>
                  <Button variant="ghost" class="justify-start gap-2 text-destructive" @click="emit('logout'); closeMobileMenu()">
                    <font-awesome-icon :icon="['fas', 'right-from-bracket']" />
                    Sair
                  </Button>
                </template>
                <Button v-else @click="emit('openAuthModal'); closeMobileMenu()" class="w-full">Entrar</Button>
              </div>
            </div>
          </SheetContent>
        </Sheet>

      </div>
    </div>
  </header>
</template>

<style scoped>
.header-bg-light {
  background-color: hsl(var(--light-pink) / 0.95);
}

.header-bg-dark {
  background-color: hsl(var(--wine-red) / 0.95);
}
</style>
