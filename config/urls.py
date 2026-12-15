from django.contrib import admin
from django.contrib.auth import logout, views as auth_views
from django.shortcuts import redirect
from django.urls import include, path

# Ajuste o caminho abaixo se suas funções estiverem em apps.eventos.views
from apps.eventos.login import views as login_views


def logout_view(request):
    logout(request)
    return redirect('/login/')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', logout_view, name='logout'),
    path('novoUsuario/', login_views.novo_usuario, name='novo_usuario'),
    path('novoUsuario/sucesso/', login_views.novo_usuario_sucesso, name='novo_usuario_sucesso'),
    path('', include('apps.eventos.urls')),
    path('eventos/', include('apps.eventos.urls')),
]