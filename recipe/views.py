from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Recipe, Category
from .forms import RecipeForm
from django.db.models import Q
from django.contrib.auth.forms import UserCreationForm

# ---------------------
# Home Page (FBV)
# ---------------------
def home(request):
    categories = Category.objects.all()
    latest_recipes = Recipe.objects.order_by('-created_at')[:6]
    return render(request, 'recipe/home.html', {
        'categories': categories,
        'latest_recipes': latest_recipes
    })

# ---------------------
# Recipe List (CBV) with search & pagination
# ---------------------
class RecipeListView(ListView):
    model = Recipe
    template_name = 'recipe_list.html'
    context_object_name = 'recipes'
    paginate_by = 6

    def get_queryset(self):
        query = self.request.GET.get('q')
        category = self.request.GET.get('category')
        qs = Recipe.objects.all().order_by('-created_at')
        if query:
            qs = qs.filter(
                Q(title__icontains=query) |
                Q(ingredients__icontains=query) |
                Q(steps__icontains=query)
            )
        if category:
            qs = qs.filter(category_id=category)
        return qs

# ---------------------
# Recipe Detail (CBV)
# ---------------------
class RecipeDetailView(DetailView):
    model = Recipe
    template_name = 'recipe_detail.html'
    context_object_name = 'recipe'

# ---------------------
# Add Recipe (CBV)
# ---------------------
class RecipeCreateView(CreateView):
    model = Recipe
    form_class = RecipeForm
    template_name = 'recipe_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Recipe added successfully!')
        return super().form_valid(form)

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'You must be logged in to add a recipe.')
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

# ---------------------
# Update Recipe (CBV)
# ---------------------
class RecipeUpdateView(UpdateView):
    model = Recipe
    form_class = RecipeForm
    template_name = 'recipe_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Recipe updated successfully!')
        return super().form_valid(form)

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.author != request.user:
            messages.error(request, 'You cannot edit this recipe.')
            return redirect('recipe-detail', pk=obj.pk)
        return super().dispatch(request, *args, **kwargs)

# ---------------------
# Delete Recipe (CBV)
# ---------------------
class RecipeDeleteView(DeleteView):
    model = Recipe
    template_name = 'recipe_confirm_delete.html'
    success_url = reverse_lazy('recipe-list')

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.author != request.user:
            messages.error(request, 'You cannot delete this recipe.')
            return redirect('recipe-detail', pk=obj.pk)
        return super().dispatch(request, *args, **kwargs)

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! Login now.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})