### A


from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Tarea
from .serializers import TareaSerializer

class TareaViewSet(viewsets.ModelViewSet):
    """
     ☆☆ API RESTful para gestionar Tareas ☆☆
    
     Métodos disponibles:

     - GET /api/v1/tareas/          → listar
     - POST /api/v1/tareas/         → crear
     - GET /api/v1/tareas/{id}/     → obtener detalle
     - PATCH /api/v1/tareas/{id}/   → actualizar
     - PUT v1/tareas/{id}/          → actualizar
     - DELETE /api/v1/tareas/{id}/  → eliminar
    """
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer
    
    def get_queryset(self):
        queryset = Tarea.objects.all()
        
        # Filtro por ID
        id_param = self.request.query_params.get('id', None)
        if id_param:
            try:
                queryset = queryset.filter(id=int(id_param))
            except (ValueError, TypeError):
                pass
        
        # Filtro por título (búsqueda parcial)
        titulo = self.request.query_params.get('titulo', None)
        if titulo:
            queryset = queryset.filter(titulo__icontains=titulo)
        
        # Filtro por estado booleano
        hecho_param = self.request.query_params.get('hecho', None)
        if hecho_param is not None:
            if str(hecho_param).lower() in ['true', '1', 'yes']:
                queryset = queryset.filter(hecho=True)
            elif str(hecho_param).lower() in ['false', '0', 'no']:
                queryset = queryset.filter(hecho=False)
        
        return queryset

    @action(detail=False, methods=['post', 'get'])
    def buscar(self, request):
        """
        Búsqueda flexible que acepta GET (query params) y POST (JSON body)
        """
        if request.method == 'POST':
            # Desde JSON body
            data = request.data
            id_param = data.get('id')
            titulo = data.get('titulo')
            hecho = data.get('hecho')
        else:
            # Desde query parameters
            id_param = request.query_params.get('id')
            titulo = request.query_params.get('titulo')
            hecho = request.query_params.get('hecho')
        
        queryset = Tarea.objects.all()
        
        # Aplicar filtros
        if id_param:
            try:
                queryset = queryset.filter(id=int(id_param))
            except (ValueError, TypeError):
                pass
        
        if titulo:
            queryset = queryset.filter(titulo__icontains=titulo)
        
        if hecho is not None:
            if str(hecho).lower() in ['true', '1', 'yes']:
                queryset = queryset.filter(hecho=True)
            elif str(hecho).lower() in ['false', '0', 'no']:
                queryset = queryset.filter(hecho=False)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)









# from rest_framework import viewsets, status
# from rest_framework.response import Response
# from rest_framework.decorators import action
# from .models import Tarea
# from .serializers import TareaSerializer

# class TareaViewSet(viewsets.ModelViewSet):  # ← DEBE ser ModelViewSet, no ViewSet
#     queryset = Tarea.objects.all()
#     serializer_class = TareaSerializer
    
#     # Esto debería habilitar automáticamente todos los métodos
#     # ModelViewSet incluye: list, create, retrieve, update, partial_update, destroy

#     def get_queryset(self):
#         queryset = Tarea.objects.all()
        
#         # Tus filtros existentes...
#         id_param = self.request.query_params.get('id', None)
#         if id_param:
#             try:
#                 queryset = queryset.filter(id=int(id_param))
#             except (ValueError, TypeError):
#                 pass
        
#         titulo = self.request.query_params.get('titulo', None)
#         if titulo:
#             queryset = queryset.filter(titulo__icontains=titulo)
        
#         hecho_param = self.request.query_params.get('hecho', None)
#         if hecho_param is not None:
#             if str(hecho_param).lower() in ['true', '1', 'yes']:
#                 queryset = queryset.filter(hecho=True)
#             elif str(hecho_param).lower() in ['false', '0', 'no']:
#                 queryset = queryset.filter(hecho=False)
        
#         return queryset

#     @action(detail=False, methods=['post', 'get'])
#     def buscar(self, request):
#         # Tu código de búsqueda...
#         if request.method == 'POST':
#             data = request.data
#             id_param = data.get('id')
#             titulo = data.get('titulo')
#             hecho = data.get('hecho')
#         else:
#             id_param = request.query_params.get('id')
#             titulo = request.query_params.get('titulo')
#             hecho = request.query_params.get('hecho')
        
#         queryset = Tarea.objects.all()
        
#         if id_param:
#             try:
#                 queryset = queryset.filter(id=int(id_param))
#             except (ValueError, TypeError):
#                 pass
        
#         if titulo:
#             queryset = queryset.filter(titulo__icontains=titulo)
        
#         if hecho is not None:
#             if str(hecho).lower() in ['true', '1', 'yes']:
#                 queryset = queryset.filter(hecho=True)
#             elif str(hecho).lower() in ['false', '0', 'no']:
#                 queryset = queryset.filter(hecho=False)
        
#         serializer = self.get_serializer(queryset, many=True)
#         return Response(serializer.data)

#     def destroy(self, request, *args, **kwargs):
#         instance = self.get_object()
#         self.perform_destroy(instance)
#         return Response(status=status.HTTP_204_NO_CONTENT)









# from rest_framework import viewsets, status
# from rest_framework.response import Response
# from rest_framework.decorators import action
# from .models import Tarea
# from .serializers import TareaSerializer

# class TareaViewSet(viewsets.ModelViewSet):
#     """
#       ☆☆ API RESTful para gestionar Tareas ☆☆
    
#       Métodos disponibles:
#       - GET /api/v1/tareas/ → listar
#       - POST /api/v1/tareas/ → crear
#       - GET /api/v1/tareas/{id}/ → obtener detalle
#       - PUT/PATCH /api/v1/tareas/{id}/ → actualizar
#       - DELETE /api/v1/tareas/{id}/ → eliminar
#      """
#     queryset = Tarea.objects.all()
#     serializer_class = TareaSerializer

#     # Asegurar que todos los métodos estén habilitados
#     http_method_names = ['get', 'post', 'put', 'patch', 'delete', 'head', 'options', 'trace']

#     def get_queryset(self):
#         queryset = Tarea.objects.all()
        
#         # Filtros para GET...
#         id_param = self.request.query_params.get('id', None)
#         if id_param:
#             try:
#                 queryset = queryset.filter(id=int(id_param))
#             except (ValueError, TypeError):
#                 pass
        
#         titulo = self.request.query_params.get('titulo', None)
#         if titulo:
#             queryset = queryset.filter(titulo__icontains=titulo)
        
#         hecho_param = self.request.query_params.get('hecho', None)
#         if hecho_param is not None:
#             if str(hecho_param).lower() in ['true', '1', 'yes']:
#                 queryset = queryset.filter(hecho=True)
#             elif str(hecho_param).lower() in ['false', '0', 'no']:
#                 queryset = queryset.filter(hecho=False)
        
#         return queryset

#     # Método PATCH personalizado para asegurar que funcione
#     def partial_update(self, request, *args, **kwargs):
#         instance = self.get_object()
#         serializer = self.get_serializer(instance, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         self.perform_update(serializer)
#         return Response(serializer.data)

#     @action(detail=False, methods=['post', 'get'])
#     def buscar(self, request):
#         # ... tu código existente de búsqueda
#         pass

#     def destroy(self, request, *args, **kwargs):
#         instance = self.get_object()
#         self.perform_destroy(instance)
#         return Response(status=status.HTTP_204_NO_CONTENT)







# from rest_framework import viewsets, status
# from rest_framework.response import Response
# from rest_framework.decorators import action
# from .models import Tarea
# from .serializers import TareaSerializer

# class TareaViewSet(viewsets.ModelViewSet):
#     """
#      ☆☆ API RESTful para gestionar Tareas ☆☆
    

#      Métodos disponibles:

#      - GET /api/v1/tareas/ → listar
#      - POST /api/v1/tareas/ → crear
#      - GET /api/v1/tareas/{id}/ → obtener detalle
#      - PUT/PATCH /api/v1/tareas/{id}/ → actualizar
#      - DELETE /api/v1/tareas/{id}/ → eliminar
#     """
#     queryset = Tarea.objects.all()    
#     serializer_class = TareaSerializer

#     def get_queryset(self):
#         queryset = Tarea.objects.all()
        
#         # Obtener parámetros de ambos métodos
#         if self.request.method == 'GET':
#             # Para parámetros query (URL)
#             params = self.request.query_params
#         else:
#             # Para JSON body (POST/PUT)
#             params = self.request.data
        
#         # Filtro por ID
#         id_param = params.get('id', None)
#         if id_param:
#             try:
#                 queryset = queryset.filter(id=int(id_param))
#             except (ValueError, TypeError):
#                 pass
        
#         # Filtro por título
#         titulo = params.get('titulo', None)
#         if titulo:
#             queryset = queryset.filter(titulo__icontains=titulo)
        
#         # Filtro por estado booleano
#         hecho_param = params.get('hecho', None)
#         if hecho_param is not None:
#             if str(hecho_param).lower() in ['true', '1', 'yes']:
#                 queryset = queryset.filter(hecho=True)
#             elif str(hecho_param).lower() in ['false', '0', 'no']:
#                 queryset = queryset.filter(hecho=False)
        
#         return queryset

#     # Endpoint específico para búsqueda con JSON
#     @action(detail=False, methods=['post', 'get','patch','delete']) ## agregado patch y delete
#     def buscar(self, request):
#         """
#         Búsqueda que acepta GET (parámetros query) y POST (JSON body)
#         """
#         if request.method == 'GET':
#             params = request.query_params
#         else:
#             params = request.data
        
#         queryset = Tarea.objects.all()
        
#         # Aplicar filtros
#         id_param = params.get('id', None)
#         if id_param:
#             try:
#                 queryset = queryset.filter(id=int(id_param))
#             except (ValueError, TypeError):
#                 pass
        
#         titulo = params.get('titulo', None)
#         if titulo:
#             queryset = queryset.filter(titulo__icontains=titulo)
        
#         hecho_param = params.get('hecho', None)
#         if hecho_param is not None:
#             if str(hecho_param).lower() in ['true', '1', 'yes']:
#                 queryset = queryset.filter(hecho=True)
#             elif str(hecho_param).lower() in ['false', '0', 'no']:
#                 queryset = queryset.filter(hecho=False)
        
#         serializer = self.get_serializer(queryset, many=True)
#         return Response(serializer.data)

#     def destroy(self, request, *args, **kwargs):
#         instance = self.get_object()
#         self.perform_destroy(instance)
#         return Response(status=status.HTTP_204_NO_CONTENT)









###############





# # from django.shortcuts import render   ## DISABLE POR MIENTRAS
# from rest_framework import viewsets, status     ###
# from rest_framework.response import Response    ###
# from django.shortcuts import get_object_or_404  #### parche 9:56
# from .models import Tarea                       ###
# from .serializers import TareaSerializer        ###
                                                

# # Create your views here.


# class TareaViewSet(viewsets.ModelViewSet):
#     """
#     ☆☆ API RESTful para gestionar Tareas ☆☆
    

#     Métodos disponibles:

#     - GET /api/v1/tareas/ → listar
#     - POST /api/v1/tareas/ → crear
#     - GET /api/v1/tareas/{id}/ → obtener detalle
#     - PUT/PATCH /api/v1/tareas/{id}/ → actualizar
#     - DELETE /api/v1/tareas/{id}/ → eliminar
#     """
#     queryset = Tarea.objects.all()
#     serializer_class = TareaSerializer

#     def get_queryset(self):
#         queryset = Tarea.objects.all()
        
#         # Filtro por ID (exacto)
#         id_param = self.request.query_params.get('id', None)
#         if id_param:
#             queryset = queryset.filter(id=id_param)
        
#         # Filtro por título (búsqueda parcial)
#         titulo = self.request.query_params.get('titulo', None)
#         if titulo:
#             queryset = queryset.filter(titulo__icontains=titulo)
        
#         # Filtro por estado (hecho)
#         hecho_param = self.request.query_params.get('hecho', None)
#         if hecho_param is not None:
#             # Convierte string a boolean
#             if hecho_param.lower() in ['true', '1', 'yes']:
#                 queryset = queryset.filter(hecho=True)
#             elif hecho_param.lower() in ['false', '0', 'no']:
#                 queryset = queryset.filter(hecho=False)
        
#         return queryset

#     def destroy(self, request, *args, **kwargs):
#         instance = self.get_object()
#         self.perform_destroy(instance)
#         return Response(status=status.HTTP_204_NO_CONTENT)

