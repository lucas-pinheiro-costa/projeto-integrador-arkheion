<script setup lang="ts">
import { computed, useAttrs } from 'vue'
import { cva, type VariantProps } from 'class-variance-authority'
import { cn } from '@/lib/utils'

/**
 * AppButton - Componente de botão padronizado do Arkheion
 *
 * Variantes:
 * - primary: Ação principal (bright-red) - destaque máximo
 * - secondary: Ação secundária (wine-red) - destaque médio
 * - tertiary: Ação terciária (outline/ghost) - destaque baixo
 *
 * Tamanhos:
 * - sm: Botões pequenos (ícones, ações secundárias)
 * - md: Padrão do site (a maioria dos botões)
 * - lg: Botões de destaque (hero section, CTAs)
 *
 * Suporte a ícones via slots (não obrigatório)
 */

const buttonVariants = cva(
  // Base: estilos compartilhados por todos os botões
  [
    'inline-flex items-center justify-center gap-2',
    'font-medium transition-all duration-200',
    'focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2',
    'disabled:pointer-events-none disabled:opacity-50',
    '[&_svg]:pointer-events-none [&_svg]:shrink-0',
    'whitespace-nowrap select-none',
  ],
  {
    variants: {
      variant: {
        // PRIMARY: Ação principal - máximo destaque
        // Light: bg bright-red, text white
        // Dark: bg bright-red (levemente mais claro), text white
        primary: [
          'bg-bright-red text-white shadow-sm',
          'hover:bg-bright-red/90 hover:shadow-md hover:scale-[1.02]',
          'active:scale-[0.98]',
        ],

        // SECONDARY: Ação secundária - destaque médio
        // Light: bg wine-red, text white
        // Dark: bg wine-red (ajustado), text off-white
        secondary: [
          'bg-wine-red text-white shadow-sm',
          'hover:bg-wine-red/90 hover:shadow-md',
          'dark:bg-wine-red dark:text-off-white',
          'dark:hover:bg-wine-red/80',
          'active:scale-[0.98]',
        ],

        // TERTIARY: Ação terciária - baixo destaque (outline)
        // Light: border wine-red, text wine-red, bg transparent
        // Dark: border off-white, text off-white, bg transparent
        tertiary: [
          'border border-wine-red text-wine-red bg-transparent',
          'hover:bg-wine-red hover:text-white',
          'dark:border-off-white dark:text-off-white',
          'dark:hover:bg-off-white/10 dark:hover:text-off-white',
          'active:scale-[0.98]',
        ],

        // GHOST: Sem fundo, sem borda - mínimo destaque
        ghost: [
          'text-foreground bg-transparent',
          'hover:bg-accent hover:text-accent-foreground',
          'active:scale-[0.98]',
        ],

        // DESTRUCTIVE: Ações perigosas (excluir, sair)
        destructive: [
          'bg-destructive text-destructive-foreground shadow-sm',
          'hover:bg-destructive/90',
          'active:scale-[0.98]',
        ],

        // DESTRUCTIVE GHOST: Ação perigosa discreta
        'destructive-ghost': [
          'text-destructive bg-transparent',
          'hover:bg-destructive/10 hover:text-destructive',
          'active:scale-[0.98]',
        ],
      },

      size: {
        // SM: Botões pequenos
        sm: 'h-8 px-3 text-xs rounded-md [&_svg]:h-3.5 [&_svg]:w-3.5',

        // MD: Padrão do site (regular)
        md: 'h-9 px-4 py-2 text-sm rounded-md [&_svg]:h-4 [&_svg]:w-4',

        // LG: Botões de destaque (hero, CTAs)
        lg: 'h-12 px-6 text-base rounded-md [&_svg]:h-5 [&_svg]:w-5',

        // ICON: Apenas ícone
        icon: 'h-9 w-9 rounded-md [&_svg]:h-4 [&_svg]:w-4',

        // ICON-SM: Ícone pequeno
        'icon-sm': 'h-8 w-8 rounded-md [&_svg]:h-3.5 [&_svg]:w-3.5',

        // ICON-LG: Ícone grande
        'icon-lg': 'h-12 w-12 rounded-md [&_svg]:h-5 [&_svg]:w-5',
      },

      // Largura total (responsivo)
      fullWidth: {
        true: 'w-full',
        false: '',
      },
    },

    defaultVariants: {
      variant: 'primary',
      size: 'md',
      fullWidth: false,
    },
  }
)

type ButtonVariants = VariantProps<typeof buttonVariants>

interface Props {
  variant?: NonNullable<ButtonVariants['variant']>
  size?: NonNullable<ButtonVariants['size']>
  fullWidth?: boolean
  disabled?: boolean
  loading?: boolean
  type?: 'button' | 'submit' | 'reset'
  as?: string | object
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'primary',
  size: 'md',
  fullWidth: false,
  disabled: false,
  loading: false,
  type: 'button',
  as: 'button',
})

const attrs = useAttrs()

const computedClass = computed(() =>
  cn(
    buttonVariants({
      variant: props.variant,
      size: props.size,
      fullWidth: props.fullWidth,
    }),
    attrs.class as string
  )
)

const isDisabled = computed(() => props.disabled || props.loading)
</script>

<template>
  <component
    :is="as"
    :type="as === 'button' ? type : undefined"
    :class="computedClass"
    :disabled="isDisabled"
  >
    <!-- Ícone de loading (substitui o slot de ícone esquerdo) -->
    <slot v-if="loading" name="loading">
      <font-awesome-icon icon="fa-solid fa-spinner" spin />
    </slot>

    <!-- Slot para ícone à esquerda -->
    <slot v-else name="icon-left" />

    <!-- Conteúdo principal -->
    <slot />

    <!-- Slot para ícone à direita -->
    <slot name="icon-right" />
  </component>
</template>
