from django.urls import path
from django.views.generic import RedirectView

from ativos import views


urlpatterns = [
    path("", RedirectView.as_view(pattern_name="lista")),
    path("ativos/", views.lista, name="lista"),
    path("ativos/novo/", views.formulario, name="novo"),
    path("ativos/<str:ativo_id>/", views.detalhe, name="detalhe"),
    path("ativos/<str:ativo_id>/editar/", views.formulario, name="editar"),
    path("ativos/<str:ativo_id>/excluir/", views.excluir, name="excluir"),
]
