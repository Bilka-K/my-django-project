from django.shortcuts import render

def home(request):
    context = {
        'name': 'Bilal',
        'age': 16,
    }

    return render(request, 'blog/home.html', context)