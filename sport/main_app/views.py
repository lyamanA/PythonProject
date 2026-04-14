from django.shortcuts import render

def index(request):
    return render(request, 'main_app/index.html', {'title': 'Главная'})

def football(request):
    return render(request, 'main_app/football.html', {'title': 'Футбол'})

def hockey(request):
    return render(request, 'main_app/hockey.html', {'title': 'Хоккей'})

def basketball(request):
    return render(request, 'main_app/basketball.html', {'title': 'Баскетбол'})