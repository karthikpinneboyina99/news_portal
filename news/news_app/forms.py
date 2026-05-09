from django import forms

from .models import News_app

class News_Form(forms.ModelForm):
    class Meta:
        model = News_app
        fields = ['image','name','category','created_at','description']
        widgets = {
            'image': forms.FileInput(attrs={'class':'form-control'}),
            'name': forms.TextInput(attrs={'class':'form-control'}),
            'category': forms.Select(attrs={'class':'form-control'}),
            'description': forms.TextInput(attrs={'class': 'form-control'}),

        }

