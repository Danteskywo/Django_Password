from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import UserProfile, Passport, DriverLicense
from .forms import UserForm, ProfileForm, PassportForm, LicenseForm


# Create your views here.
def user_create(request):
    if request.method == "POST":
        user_form = UserForm(request.POST)
        if user_form.is_valid():
            user = user_form.save()

            UserProfile.objects.create(user=user)
            return redirect('profile_edit', user_id=user.id)
    else:
        user_form = UserForm()
    return render(request, 'user_profile.html', 'passport_form.html', context)

def profile_edit(request, user_id):
    profile = UserProfile.objects.get(user_id=user_id)

    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('passport_create',user_id=user_id)
    else:
        form = ProfileForm(instance=profile)
    return render (request, 'profile_form.html', {'form':form})

def passport_create(request, user_id):
    profile = UserProfile.objects.get(user_id=user_id)
    if request.method == "POST":
        form = PassportForm(request.POST)
        if form.is_valid():
            passport = form.save(commit=False)
            passport.user_profile = profile
            passport.save()
            return redirect('license_create', user_id=user_id)
    else:
        form = PassportForm()
    return render(request, "passport_form.html", {'form':form})
    
def license_create(request, user_id):
    profile = UserProfile.objects.get(user_id=user_id)

    if request.method == "POST":
        form = LicenseForm(request.POST)
        if form.is_valid():
            license = form.save(commit=False)
            license.user_profile = profile
            license.save()
            return HttpResponse("Данные сохранились!")
    else:
        form = LicenseForm()
    return render(request, 'license_form.html',{'form':form})

def all_data(request):
    profiles = UserProfile.objects.all()
    return render(request, 'all_data.html', {'profiles':profiles})









