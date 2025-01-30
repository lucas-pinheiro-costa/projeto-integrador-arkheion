from django.contrib import admin
from .models import Ficha, Pericia, Atributo, Ataque, Classe, Origem, Raca, Habilidade

admin.site.register(Ficha)
admin.site.register(Pericia)

class AtributoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'id', 'valor', 'bonus']
admin.site.register(Atributo, AtributoAdmin)

admin.site.register(Classe)
admin.site.register(Origem)
admin.site.register(Ataque)
admin.site.register(Habilidade)
admin.site.register(Raca)
