from django.shortcuts import render
from django.utils.translation import get_language

def static(request):
    lang = get_language()
    if lang == 'fr':
        return render(request, 'features/static_fr.html', {})
    return render(request, 'features/static.html', {})

def second_order(request):
    lang = get_language()
    if lang == 'fr':
        return render(request, 'features/secondorder_fr.html', {})
    return render(request, 'features/secondorder.html', {})

def buckling(request):
    lang = get_language()
    if lang == 'fr':
        return render(request, 'features/buckling_fr.html', {})
    return render(request, 'features/buckling.html', {})

def modal(request):
    lang = get_language()
    if lang == 'fr':
        return render(request, 'features/modal_fr.html', {})
    return render(request, 'features/modal.html', {})