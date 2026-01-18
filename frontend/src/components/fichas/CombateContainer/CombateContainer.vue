<script setup lang="ts">
import {
  Tabs,
  TabsContent,
  TabsList,
  TabsTrigger,
} from '@/components/ui/tabs'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Sword, Sparkles } from 'lucide-vue-next'

import AtaquesPersonagem from './Ataques/AtaquesPersonagem.vue'
import HabilidadesPersonagem from './Habilidades/HabilidadesPersonagem.vue'
</script>

<template>
  <Card class="w-full h-full flex flex-col overflow-hidden bg-card border-border">

    <Tabs default-value="ataques" class="flex flex-col h-full w-full">

      <CardHeader class="pb-0 border-b shrink-0 space-y-4">
        <div class="flex items-center justify-between">
          <CardTitle class="text-xl font-title text-primary dark:text-foreground">
            Combate & Poderes
          </CardTitle>
        </div>

        <TabsList class="grid w-full grid-cols-2">
          <TabsTrigger value="ataques" class="flex items-center gap-2">
            <Sword class="w-4 h-4" />
            <span>Ataques</span>
          </TabsTrigger>
          <TabsTrigger value="habilidades" class="flex items-center gap-2">
            <Sparkles class="w-4 h-4" />
            <span>Habilidades</span>
          </TabsTrigger>
        </TabsList>
      </CardHeader>

      <CardContent class="flex-1 overflow-y-auto custom-scrollbar p-4 bg-muted/5">

        <TabsContent value="ataques" class="mt-0 h-full">
          <div class="animate-in fade-in zoom-in-95 duration-200 space-y-4 pb-4">
            <AtaquesPersonagem />
          </div>
        </TabsContent>

        <TabsContent value="habilidades" class="mt-0 h-full">
          <div class="animate-in fade-in zoom-in-95 duration-200 space-y-4 pb-4">
            <HabilidadesPersonagem />
          </div>
        </TabsContent>

      </CardContent>
    </Tabs>
  </Card>
</template>
