from django import forms
from .models import Recipe

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'ingredients', 'steps', 'image', 'category']
        widgets = {
            'ingredients': forms.Textarea(attrs={'rows':4, 'class':'w-full p-2 border rounded'}),
            'steps': forms.Textarea(attrs={'rows':6, 'class':'w-full p-2 border rounded'}),
            'title': forms.TextInput(attrs={'class':'w-full p-2 border rounded'}),
            'category': forms.Select(attrs={'class':'w-full p-2 border rounded'}),
            'image': forms.ClearableFileInput(attrs={'class':'w-full p-2 border rounded'}),
        }
