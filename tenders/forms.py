from django import forms
from .models import Tender, Bid


class TenderForm(forms.ModelForm):
    class Meta:
        model = Tender
        fields = ['title', 'description', 'project_type', 'estimated_budget', 'deadline', 'location']
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }
        labels = {
            'title': 'Sarlavha',
            'description': 'Tavsif',
            'project_type': 'Loyiha turi',
            'estimated_budget': 'Taxminiy byudjet',
            'deadline': 'Muddati',
            'location': 'Manzil',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field_name != 'description':
                field.widget.attrs['class'] = 'form-control'
            else:
                field.widget.attrs['class'] = 'form-control'


class BidForm(forms.ModelForm):
    class Meta:
        model = Bid
        fields = ['price', 'delivery_period', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 4}),
        }
        labels = {
            'price': 'Taklif etilayotgan narx',
            'delivery_period': 'Yetkazib berish muddati (kun)',
            'comment': 'Izoh',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field_name != 'comment':
                field.widget.attrs['class'] = 'form-control'
            else:
                field.widget.attrs['class'] = 'form-control'
