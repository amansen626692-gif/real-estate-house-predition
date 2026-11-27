from django import forms
from .models import Property, PropertyImage


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault('widget', MultipleFileInput(attrs={'multiple': True, 'accept': 'image/*'}))
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_clean = super().clean
        if isinstance(data, (list, tuple)):
            return [single_clean(item, initial) for item in data]
        return [single_clean(data, initial)] if data else []


class PropertyForm(forms.ModelForm):
    images = MultipleFileField(required=True, help_text='Upload at least one image. You can select multiple images.')

    class Meta:
        model = Property
        fields = [
            'title', 'description', 'location', 'area', 'bedrooms', 'floor',
            'bathrooms', 'balcony', 'ownership', 'furnishing', 'contact_name',
            'contact_phone', 'contact_email', 'price',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'price': forms.NumberInput(attrs={'min': '1', 'step': '0.01'}),
            'contact_phone': forms.TextInput(attrs={'placeholder': '10-digit mobile number'}),
        }

    def clean_images(self):
        files = self.cleaned_data['images']
        if not files and self.fields['images'].required:
            raise forms.ValidationError('Please upload at least one property image.')
        if len(files) > 10:
            raise forms.ValidationError('You can upload a maximum of 10 images.')
        for image in files:
            if not image.content_type.startswith('image/'):
                raise forms.ValidationError('Only image files are allowed.')
            if image.size > 5 * 1024 * 1024:
                raise forms.ValidationError('Each image must be 5 MB or smaller.')
        return files


class PropertyFilterForm(forms.Form):
    min_price = forms.DecimalField(required=False, min_value=0, label='Minimum price')
    max_price = forms.DecimalField(required=False, min_value=0, label='Maximum price')
    location = forms.CharField(required=False, label='Location')
    min_area = forms.IntegerField(required=False, min_value=0, label='Minimum area (sq ft)')
    max_area = forms.IntegerField(required=False, min_value=0, label='Maximum area (sq ft)')
    bedrooms = forms.IntegerField(required=False, min_value=0)
    bathrooms = forms.IntegerField(required=False, min_value=0)
    furnishing = forms.ChoiceField(required=False, choices=[('', 'Any furnishing')] + Property.FURNISHING_CHOICES)
    ownership = forms.ChoiceField(required=False, choices=[('', 'Any ownership')] + Property.OWNERSHIP_CHOICES)
