### A
 

#from django.contrib import admin                   # DISABLE MIENTRAS  
from django.urls import path, include               ###
from rest_framework.routers import DefaultRouter    ###
from .views import TareaViewSet                     ###

router = DefaultRouter()
router.register(r'tareas', TareaViewSet, basename='tarea')

urlpatterns = [
#    path('admin/', admin.site.urls),       ### DISABLE MIENTRAS
    path('', include(router.urls)),
]