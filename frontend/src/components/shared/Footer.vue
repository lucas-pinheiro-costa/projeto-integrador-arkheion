<script setup lang="ts">
import { Separator } from '@/components/ui/separator'
</script>

<template>
  <footer class="dark w-full bg-background text-foreground py-10 px-6 mt-auto border-t border-border">
    <div class="container mx-auto space-y-6">

      <div class="flex flex-col gap-3 text-sm font-light">
        <a href="#" class="text-[hsl(var(--off-white))] hover:underline transition-opacity hover:opacity-80">Entre em contato!</a>
        <a href="#" class="text-[hsl(var(--off-white))] hover:underline transition-opacity hover:opacity-80">Política de Privacidade</a>
        <a href="https://jamboeditora.com.br/produto/tormenta20-edicao-jogo-do-ano/" class="text-[hsl(var(--off-white))] hover:underline font-medium transition-opacity hover:opacity-80">Compre Tormenta20</a>
      </div>

      <Separator class="bg-foreground/20" />

      <div class="text-xs sm:text-sm font-light leading-relaxed opacity-70">
        Tormenta20 é um produto oficial da Jambô Editora e seus respectivos criadores, todos os direitos reservados.
      </div>
    </div>
  </footer>
</template>
