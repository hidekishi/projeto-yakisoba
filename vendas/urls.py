from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('editar/<int:pk>/', views.editar_venda, name='editar_venda'),
    path('detalhes/<int:pk>/', views.detalhes_venda, name='detalhes_venda'),
    path('marcar-retirado/<int:pk>/', views.marcar_retirado, name='marcar_retirado'),
    path('desmarcar-retirado/<int:pk>/', views.desmarcar_retirado, name='desmarcar_retirado'),
    path('importar/', views.importar_excel, name='importar_excel'),
    path('exportar/', views.exportar_excel, name='exportar_excel'),
    path('registro-rapido/', views.registro_rapido, name='registro_rapido'),
]
