<script setup lang="ts">
import { ref, computed } from 'vue'
import { useToast } from '@/components/ui/toast/use-toast'
import { useAuthStore } from '@/stores/auth.store'

// Importações dos componentes
import { Button } from '@/components/ui/button'
import { Card, CardHeader, CardTitle, CardDescription, CardContent, CardFooter } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Checkbox } from '@/components/ui/checkbox'
import { Textarea } from '@/components/ui/textarea'
import { Badge } from '@/components/ui/badge'
import { Separator } from '@/components/ui/separator'
import { Alert, AlertTitle, AlertDescription } from '@/components/ui/alert'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog'
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuLabel, DropdownMenuSeparator, DropdownMenuTrigger } from '@/components/ui/dropdown-menu'
import { Toaster } from '@/components/ui/toast'

// Componentes shared
import Header from '@/components/shared/Header.vue'
import Footer from '@/components/shared/Footer.vue'

const authStore = useAuthStore()
const isLoggedIn = computed(() => authStore.isLoggedIn)

const { toast } = useToast()
const checkboxValue = ref(false)

const showToast = () => {
  toast({
    title: "Notificação Ativada",
    description: "O componente de toast está funcionando corretamente!",
  })
}

function onLogout() {
  authStore.logout()
}

function onUserUpdated() {
  authStore.refreshUserData()
}

function onLoginSuccess() {
  authStore.refreshUserData()
}
</script>

<template>
  <div class="flex flex-col min-h-screen">
    <Toaster />

    <!-- Header novo -->
    <Header
      :isLoggedIn="isLoggedIn"
      @logout="onLogout"
      @userUpdated="onUserUpdated"
      @loginSuccess="onLoginSuccess"
    />

    <main class="flex-1 container mx-auto p-10 space-y-10">
      <header class="space-y-2">
        <h1 class="text-4xl font-extrabold tracking-tight">UI Preview - Arkheion</h1>
        <p class="text-muted-foreground">Testando a integração dos componentes Shadcn-Vue com a paleta Tormenta20.</p>
        <Separator />
      </header>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
        <section class="space-y-4">
          <h2 class="text-2xl font-semibold text-wine-red">Feedback</h2>
          <Alert>
            <AlertTitle>Atenção!</AlertTitle>
            <AlertDescription>Este é um teste do componente de alerta.</AlertDescription>
          </Alert>

          <div class="flex gap-2">
            <Badge>Default</Badge>
            <Badge variant="secondary" class="bg-mustard text-dark-brown">Especial</Badge>
            <Badge variant="outline" class="border-wine-red text-wine-red">Ficha T20</Badge>
          </div>

          <Button @click="showToast" variant="outline">Testar Toast</Button>
        </section>

        <section class="space-y-4">
          <h2 class="text-2xl font-semibold text-wine-red">Interação</h2>
          <div class="flex gap-4">
            <Dialog>
              <DialogTrigger as-child>
                <Button>Abrir Dialog</Button>
              </DialogTrigger>
              <DialogContent>
                <DialogHeader>
                  <DialogTitle>Você tem certeza?</DialogTitle>
                  <DialogDescription>Isso testará a camada de overlay e animação do Dialog.</DialogDescription>
                </DialogHeader>
                <DialogFooter>
                  <Button type="submit">Confirmar</Button>
                </DialogFooter>
              </DialogContent>
            </Dialog>

            <DropdownMenu>
              <DropdownMenuTrigger as-child>
                <Button variant="secondary">Menu Dropdown</Button>
              </DropdownMenuTrigger>
              <DropdownMenuContent>
                <DropdownMenuLabel>Minha Conta</DropdownMenuLabel>
                <DropdownMenuSeparator />
                <DropdownMenuItem>Perfil</DropdownMenuItem>
                <DropdownMenuItem class="text-destructive">Sair</DropdownMenuItem>
              </DropdownMenuContent>
            </DropdownMenu>
          </div>
        </section>

        <Card class="md:col-span-2 border-wine-red/20">
          <CardHeader>
            <CardTitle>Criar Novo Personagem</CardTitle>
            <CardDescription>Teste de inputs com a paleta do projeto.</CardDescription>
          </CardHeader>
          <CardContent class="space-y-4">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div class="space-y-2">
                <Label for="name">Nome</Label>
                <Input id="name" placeholder="Ex: Lionheart" />
              </div>
              <div class="space-y-2">
                <Label>Classe</Label>
                <Select>
                  <SelectTrigger>
                    <SelectValue placeholder="Selecione..." />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="guerreiro">Guerreiro</SelectItem>
                    <SelectItem value="mago">Mago</SelectItem>
                  </SelectContent>
                </Select>
              </div>
            </div>

            <div class="space-y-2">
              <Label for="bio">Biografia</Label>
              <Textarea id="bio" placeholder="Conte a história..." />
            </div>

            <div class="flex items-center space-x-2">
              <Checkbox id="terms" v-model:checked="checkboxValue" />
              <label for="terms" class="text-sm font-medium leading-none">
                Aceito os termos e condições
              </label>
            </div>
          </CardContent>
          <CardFooter>
            <Button class="w-full bg-wine-red hover:bg-wine-red/90 text-off-white">Salvar Ficha</Button>
          </CardFooter>
        </Card>

        <section class="md:col-span-2 space-y-4 pb-10">
          <h2 class="text-2xl font-semibold text-wine-red">Organização</h2>
          <Tabs default-value="tab1" class="w-full">
            <TabsList class="grid w-full grid-cols-2">
              <TabsTrigger value="tab1">Atributos</TabsTrigger>
              <TabsTrigger value="tab2">Inventário</TabsTrigger>
            </TabsList>
            <TabsContent value="tab1" class="border border-wine-red/10 p-4 rounded-md">
              Conteúdo dos Atributos.
            </TabsContent>
            <TabsContent value="tab2" class="border border-wine-red/10 p-4 rounded-md">
              Lista de itens.
            </TabsContent>
          </Tabs>
        </section>
      </div>
    </main>

    <Footer />
  </div>
</template>
