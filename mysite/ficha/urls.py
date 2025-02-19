from django.urls import path
from . import views

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('personagens', views.PersonagensView.as_view(), name='personagens'),
    path('personagens/<int:ficha_id>/combate', views.FichaCombateView.as_view(), name='ficha_combate'),
    path('personagens/<int:ficha_id>/habilidades', views.FichaHabilidadesView.as_view(), name='ficha_habilidades'),
    path('ficha/<int:pk>/delete/', views.FichaDeleteView.as_view(), name='ficha_delete'),
    path("ficha/nova/", views.CriarFichaView.as_view(), name='criar_ficha'),
    path('personagens/<int:ficha_id>/habilidades/adicionar/', views.AddHabilidadeView.as_view(), name='add_habilidade'),
    path("ficha/<int:ficha_id>/remove_habilidade/", views.RemoveHabilidadeView.as_view(), name="remove_habilidade"),
    path('escolher_subir_nivel/<int:ficha_id>/', views.escolher_subir_nivel, name='escolher_subir_nivel'),
    path('subir_nivel_classe/<int:ficha_id>/<int:classe_id>/', views.subir_nivel_classe, name='subir_nivel_classe'),
    path('deletar_classe/<int:ficha_id>/<int:classe_id>/', views.deletar_classe, name='deletar_classe'),
    path('adicionar_nova_classe/<int:ficha_id>/', views.adicionar_nova_classe, name='adicionar_nova_classe'),
    path('atualizar_outros/<int:ficha_id>/', views.AtualizarOutrosView.as_view(), name='atualizar_outros'),
]