from django.urls import path, include
#from rest_framework import routers
from .views import NewGuiaAPIView, ListGuiaAPIView,UpdateGuiaAPIView,DeleteGuiaAPIView

#router = routers.DefaultRouter()
#router.register(r'guias', views.GuiaViewSet)
##router.register(r'crear-guia', views.GuiaCreate)

urlpatterns = [
    path('crear-guia/', NewGuiaAPIView.as_view(), name='crea-guia'),
    path('obtener-guias/', ListGuiaAPIView.as_view(), name='obtener-guias'),
    path('actualizar-guia/<int:pk>', UpdateGuiaAPIView.as_view(), name='actualizar-guia'),
    path('eliminar-guia/<int:pk>', DeleteGuiaAPIView.as_view(), name='eliminar-guia')
]

#from django.urls                    import path
#from rest_framework.authtoken.views import obtain_auth_token
#from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

#from user_app.views                 import registration_view, logout_view


#urlpatterns = [
#    #path("login/", obtain_auth_token),
#    path("api/guias/", views.GuiaViewSet),
#   path("api/crear-guia/", views.GuiaCreate),
#    path("api/token/refresh", TokenRefreshView.as_view()),
#]