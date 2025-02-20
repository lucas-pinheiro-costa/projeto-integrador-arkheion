from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('personagens', views.PersonagensView.as_view(), name='personagens'),
    path('personagens/<int:ficha_id>/combate', views.FichaCombateView.as_view(), name='ficha_combate'),
    path('personagens/<int:ficha_id>/habilidades', views.FichaHabilidadesView.as_view(), name='ficha_habilidades'),
    path('ficha/<int:pk>/delete/', views.FichaDeleteView.as_view(), name='ficha_delete'),
    path("ficha/nova/", views.CriarFichaView.as_view(), name='criar_ficha'),
    path("ficha/<int:ficha_id>/atualizar/", views.AtualizarFichaView.as_view(), name="atualizar_ficha"),
    path('personagens/<int:ficha_id>/habilidades/adicionar/', views.AddHabilidadeView.as_view(), name='add_habilidade'),
    path("ficha/<int:ficha_id>/remove_habilidade/", views.RemoveHabilidadeView.as_view(), name="remove_habilidade"),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('atualizar_bonus/<int:pericia_id>/', views.AtualizarBonusView.as_view(), name='atualizar_bonus'),
    path('atualizar_atributo_chave/<int:pericia_id>/', views.AtualizarAtributoChaveView.as_view(), name='atualizar_atributo_chave'),
    path('atualizar_treinamento/<int:pericia_id>/', views.AtualizarTreinamentoView.as_view(), name='atualizar_treinamento')
    
]