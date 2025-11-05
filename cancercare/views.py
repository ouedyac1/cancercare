from django.shortcuts import render

# Create your views here.



def acceuil(request):
    # return render(request,"pages/acceuil.html")
     return render(request,"base.html")

def profile(request):
     return render(request,"pages/profile.html")
