from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('autos/', views.lista_autos, name='lista_autos'),
    path('autos/nuevo/', views.registrar_auto, name='registrar_auto'),
    path('autos/<int:pk>/', views.detalle_auto, name='detalle_auto'),
    path('autos/<int:pk>/editar/', views.editar_auto, name='editar_auto'),
    path('autos/<int:pk>/eliminar/', views.eliminar_auto, name='eliminar_auto'),
    path('autos/<int:pk>/pdf/', views.generar_pdf, name='generar_pdf'),
    path('servicios/<int:pk>/editar/', views.editar_servicio, name='editar_servicio'),
    path('autos/<int:pk>/servicio/', views.registrar_servicio, name='registrar_servicio'),
    path('servicios/<int:pk>/eliminar/', views.eliminar_servicio, name='eliminar_servicio'),
    path('servicios/<int:pk>/estado/', views.cambiar_estado_servicio, name='cambiar_estado_servicio'),
    path('buscar/', views.buscar, name='buscar'),
]