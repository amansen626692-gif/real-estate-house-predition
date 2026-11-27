from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

from .forms import HouseForm
from .ml_model import predict_price
from .models import Prediction

MODEL_MISSING = "Model file not found. Put house_model.pkl inside the ml_models folder."


def save_prediction(user, data, price):
    Prediction.objects.create(user=user, predicted_price=price, **data)


def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("home")
    return render(request, "register.html", {"form": form})


@login_required
def home(request):
    #Predict the price of one house
    result = None
    if request.method == "POST":
        form = HouseForm(request.POST)
        if form.is_valid():
            try:
                result = predict_price(form.cleaned_data)
                save_prediction(request.user, form.cleaned_data, result)
            except FileNotFoundError:
                messages.error(request, MODEL_MISSING)
    else:
        form = HouseForm()
    return render(request, "home.html", {"form": form, "result": result})


@login_required
def compare(request):
   #Compare the price of two houses
    price1 = price2 = None
    if request.method == "POST":
        form1 = HouseForm(request.POST, prefix="h1")
        form2 = HouseForm(request.POST, prefix="h2")
        if form1.is_valid() and form2.is_valid():
            try:
                price1 = predict_price(form1.cleaned_data)
                price2 = predict_price(form2.cleaned_data)
                save_prediction(request.user, form1.cleaned_data, price1)
                save_prediction(request.user, form2.cleaned_data, price2)
            except FileNotFoundError:
                messages.error(request, MODEL_MISSING)
    else:
        form1 = HouseForm(prefix="h1")
        form2 = HouseForm(prefix="h2")

    context = {"form1": form1, "form2": form2, "price1": price1, "price2": price2}
    if price1 is not None:
        context["difference"] = abs(price1 - price2)
        context["cheaper"] = "House 1" if price1 < price2 else "House 2"
    return render(request, "compare.html", context)


@login_required
def history(request):
#Show saved predictions of the logged in user
    items = Prediction.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "history.html", {"items": items})


# Property marketplace: every authenticated user can list a property.
from django.db.models import Q
from django.shortcuts import get_object_or_404
from .models import Property, PropertyImage
from .property_forms import PropertyForm, PropertyFilterForm


@login_required
def sell_property(request):
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            prop = form.save(commit=False)
            prop.seller = request.user
            prop.save()
            for image in form.cleaned_data['images']:
                PropertyImage.objects.create(property=prop, image=image)
            messages.success(request, 'Your property has been listed successfully.')
            return redirect('property_detail', pk=prop.pk)
    else:
        form = PropertyForm(initial={
            'contact_name': request.user.get_full_name() or request.user.username,
            'contact_email': request.user.email,
        })
    return render(request, 'sell.html', {'form': form})


@login_required
def buy_properties(request):
    form = PropertyFilterForm(request.GET or None)
    properties = Property.objects.filter(is_active=True).prefetch_related('images')
    if form.is_valid():
        data = form.cleaned_data
        if data.get('min_price') is not None:
            properties = properties.filter(price__gte=data['min_price'])
        if data.get('max_price') is not None:
            properties = properties.filter(price__lte=data['max_price'])
        if data.get('location'):
            properties = properties.filter(location__icontains=data['location'].strip())
        if data.get('min_area') is not None:
            properties = properties.filter(area__gte=data['min_area'])
        if data.get('max_area') is not None:
            properties = properties.filter(area__lte=data['max_area'])
        if data.get('bedrooms') is not None:
            properties = properties.filter(bedrooms=data['bedrooms'])
        if data.get('bathrooms') is not None:
            properties = properties.filter(bathrooms=data['bathrooms'])
        if data.get('furnishing'):
            properties = properties.filter(furnishing=data['furnishing'])
        if data.get('ownership'):
            properties = properties.filter(ownership=data['ownership'])
    return render(request, 'buy.html', {'form': form, 'properties': properties})


@login_required
def property_detail(request, pk):
    prop = get_object_or_404(Property.objects.prefetch_related('images'), pk=pk, is_active=True)
    return render(request, 'property_detail.html', {'property': prop})


@login_required
def my_properties(request):
    properties = Property.objects.filter(seller=request.user).prefetch_related('images')
    return render(request, 'my_properties.html', {'properties': properties})


@login_required
def edit_property(request, pk):
    prop = get_object_or_404(Property, pk=pk, seller=request.user)
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=prop)
        # Images are optional when editing; retain existing images if none are selected.
        if not request.FILES.getlist('images'):
            form.fields['images'].required = False
        if form.is_valid():
            form.save()
            for image in form.cleaned_data.get('images', []):
                PropertyImage.objects.create(property=prop, image=image)
            messages.success(request, 'Your property listing has been updated.')
            return redirect('property_detail', pk=prop.pk)
    else:
        form = PropertyForm(instance=prop)
        form.fields['images'].required = False
    return render(request, 'sell.html', {'form': form, 'editing': True, 'property': prop})


@login_required
def delete_property(request, pk):
    prop = get_object_or_404(Property, pk=pk, seller=request.user)
    if request.method == 'POST':
        prop.delete()
        messages.success(request, 'Your property listing has been deleted.')
        return redirect('my_properties')
    return render(request, 'confirm_delete_property.html', {'property': prop})
