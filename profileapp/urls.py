from django.urls import path
from .views import home_view, profile_view, delete_profile, login_view, logout_view


urlpatterns = [
    path('', home_view, name='home'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
    # path('profile/add/', add_profile, name='add_profile'),
    path('profile/delete/<int:profile_id>/', delete_profile, name='delete_profile'),
]

