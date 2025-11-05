from django.urls import path
from . import views

urlpatterns = [
    path("", views.acceuil,name="acceuil"),
    #path("", views.contact,name="contact"),
   # path("", views.apropos,name="apropos"),
    path("profil", views.profile,name="profile"),
    #path("profile/", views.profile, name="profile")
]