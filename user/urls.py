from django.urls import path
from . import views, api_views

app_name = 'user'

urlpatterns = [
    path('', views.login_view, name='index'),
    path('profile/', views.user_profile, name='profile'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('search/', views.search, name='search'),
    path('profile/<str:username>/', views.user_profile, name='user_profile'),
    path('api/users/', api_views.user_list, name='api_users'),
    path('api/me/', api_views.me, name='api_me'),

]