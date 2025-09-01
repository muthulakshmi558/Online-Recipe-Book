from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import (
    RecipeListView,
    RecipeDetailView,
    RecipeCreateView,
    RecipeUpdateView,
    RecipeDeleteView,
)

urlpatterns = [
    path('', views.home, name='home'),

    # Recipe CRUD + List/Detail
    path('recipe/', RecipeListView.as_view(), name='recipe-list'),
    path('recipe/<int:pk>/', RecipeDetailView.as_view(), name='recipe-detail'),
    path('recipe/add/', RecipeCreateView.as_view(), name='add-recipe'),
    path('recipe/<int:pk>/edit/', RecipeUpdateView.as_view(), name='edit-recipe'),
    path('recipe/<int:pk>/delete/', RecipeDeleteView.as_view(), name='delete-recipe'),

    # Auth (FBV or Django built-in CBV)
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('signup/', views.signup, name='signup'),  # FBV in views.py for user registration
]
