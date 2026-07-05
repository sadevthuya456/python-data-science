"""
URL configuration for data_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from data_app import views

urlpatterns = [
    # Admin URL
    path('admin/', admin.site.urls),
    
    # Home page
    path('', views.home, name='home'),
    
    # Data app URLs
    path('data/', views.data_list, name='data_list'),
    path('data/new/', views.create_data, name='create_data'),
    path('data/<int:pk>/', views.data_detail, name='data_detail'),
    path('data/<int:pk>/update/', views.DataUpdateView.as_view(), name='data_update'),
    path('data/<int:pk>/delete/', views.DataDeleteView.as_view(), name='data_delete'),
    
    # Authentication URLs
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]