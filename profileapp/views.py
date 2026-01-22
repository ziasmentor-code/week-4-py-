from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Profile

# Home Page
def home_view(request):
    return render(request, 'home.html')

# Login Page
def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('profile')  # after login go to profile page
        else:
            error = "Invalid username or password"
    return render(request, 'login.html', {'error': error})

# Logout
def logout_view(request):
    logout(request)
    return redirect('login')

# Profile Page (login required)
@login_required(login_url='login')
def profile_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        bio = request.POST.get('bio')
        phone = request.POST.get('phone')
        avatar = request.FILES.get('avatar')

        # Assign the logged-in user
        Profile.objects.create(
            user=request.user,
            name=name,
            bio=bio,
            phone=phone,
            avatar=avatar
        )
        return redirect('profile')

    # Show only the logged-in user's profiles
    profiles = Profile.objects.filter(user=request.user)
    return render(request, 'profile.html', {'profiles': profiles})

# Delete Profile
@login_required(login_url='login')
def delete_profile(request, profile_id):
    profile = get_object_or_404(Profile, id=profile_id, user=request.user)
    profile.delete()
    return redirect('profile')
