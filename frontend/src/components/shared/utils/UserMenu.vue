<script setup lang="ts">
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth.store'

// Shadcn UI
import AppButton from '@/components/shared/AppButton.vue'
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu'

const emit = defineEmits(['logout', 'openAuthModal'])
const authStore = useAuthStore()
const router = useRouter()

const nomeUsuario = computed(() => {
  const { first_name, last_name, username } = authStore.user || {}
  return [first_name, last_name].filter(Boolean).join(' ') || username || 'Usuário'
})

function irParaPerfil() {
  router.push('/perfil')
}

function handleLogout() {
  emit('logout')
}
</script>

<template>
  <DropdownMenu v-if="authStore.isLoggedIn" :modal="false">
    <DropdownMenuTrigger as-child>
      <Button variant="ghost" class="gap-2 focus-visible:ring-0">
        {{ nomeUsuario }}
        <font-awesome-icon :icon="['fas', 'chevron-down']" class="text-xs opacity-70" />
      </Button>
    </DropdownMenuTrigger>

    <DropdownMenuContent align="end" class="w-56">
      <DropdownMenuLabel>Minha Conta</DropdownMenuLabel>
      <DropdownMenuSeparator />

      <DropdownMenuItem as-child>
        <button
          @click="irParaPerfil"
          class="w-full flex cursor-pointer select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none transition-colors hover:bg-accent hover:text-accent-foreground text-left"
        >
          <font-awesome-icon :icon="['fas', 'user']" class="mr-2 h-4 w-4" />
          Ver Perfil
        </button>
      </DropdownMenuItem>

      <DropdownMenuSeparator />

      <DropdownMenuItem as-child>
        <button
          @click="handleLogout"
          class="w-full flex cursor-pointer select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none transition-colors hover:bg-accent hover:text-accent-foreground text-destructive focus:text-destructive text-left"
        >
          <font-awesome-icon :icon="['fas', 'right-from-bracket']" class="mr-2 h-4 w-4" />
          Sair
        </button>
      </DropdownMenuItem>
    </DropdownMenuContent>
  </DropdownMenu>

  <AppButton v-else @click="emit('openAuthModal')">
    <template #icon-left>
      <font-awesome-icon :icon="['fas', 'right-to-bracket']" class="mr-2" />
    </template>
    Entrar
  </AppButton>
</template>
