from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    # List of animatronics
    path('list', views.animatronic_list, name='animatronic_list'),

    # Create a new animatronic
    path('new', views.animatronic_new, name='animatronic_new'),

    # View Details
    path('<int:pk>/view', views.animatronic_view, name='animatronic_view'),

    # Edit/Update (UpdateView)
    path('<int:pk>/edit', views.AnimatronicUpdate.as_view(), name='animatronic_edit'),

    # Delete (DeleteView)
    path('<int:pk>/delete', views.AnimatronicDelete.as_view(), name='animatronic_delete'),

    # User Register
    path('newuser', views.register, name='register'),

    # Login (LoginView)
    path('login', LoginView.as_view(template_name='freddyapp/login.html'), name='login'),

    # Logout (LogoutView)
    path('logout', LogoutView.as_view(), name='logout'),

    # Dark Theme / cookie
    path('theme', views.set_dark_theme, name='set_dark_theme'),
    path('clearcookies', views.clear_cookies, name='clear_cookies'),
]
