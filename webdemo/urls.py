from django.urls import path

from . import views

# one url for each page
urlpatterns = [
    path('', views.home, name='home'),
    path('session-demo/', views.session_demo, name='session_demo'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('protected/', views.protected_view, name='protected'),
    path('contact/', views.contact_view, name='contact'),
    path('register/', views.register_view, name='register'),
]
