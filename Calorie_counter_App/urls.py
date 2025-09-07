from django.urls import path
from Calorie_counter_App.views import *

urlpatterns = [
#authentication url
    path('', loginPage, name='loginPage'),
    path('registerPage/', registerPage, name='registerPage'),
    path('logoutpage/', logoutpage, name='logoutpage'),
    path('dashboard/', dashboard, name='dashboard'),
    
#profle
    path('profilepage/', profilepage, name='profilepage'),
    path('update_Profile/', update_Profile, name='update_Profile'),
    

#calorie
    path('add_calorie/', add_calorie, name='add_calorie'),
    path('edit_calorie/<int:pk>/', edit_calorie, name='edit_calorie'),
    path('delete_calorie/<int:pk>/', delete_calorie, name='delete_calorie'),
]