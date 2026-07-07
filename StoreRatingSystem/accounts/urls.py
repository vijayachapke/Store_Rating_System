from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('owner-dashboard/', views.owner_dashboard, name='owner_dashboard'),
    path('user-dashboard/', views.user_dashboard, name='user_dashboard'),
    path('add-store/', views.add_store, name='add_store'),
    path('stores/', views.store_list, name='store_list'),
    path('rate-store/<int:store_id>/', views.rate_store, name='rate_store'),
path('rate/<int:store_id>/', views.rate_store, name='rate_store'),
]