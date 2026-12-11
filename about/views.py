from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    context = {
        "ism": "Mavlonbek",
        "familiya": "Abduvoxidov",
        "yosh": 19,
        "universitet": "Qo'qon davlat universiteti",
        "fakultet": "Tabiiy fanlar va iqtisodiyot fakulteti",
        "yonalish": "Buxgalteriya hisobi",
        "guruh": "01/25-Bux"
    }
    return render(request, "about/home.html", context)
