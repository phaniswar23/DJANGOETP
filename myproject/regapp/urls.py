from django.urls import path
from . import views

urlpatterns = [
    path('', views.workshop_list, name='home'),

    path('register/<int:workshop_id>/',views.register,name='register'),

    path('confirmation/<int:participant_id>/',views.confirmation,name='confirmation'),
    path('add-workshops/', views.add_workshops, name='add_workshops'),
]