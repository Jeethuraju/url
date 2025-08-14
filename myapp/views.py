from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
import random, string
from .models import URL  

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def home(request):
    if request.method == 'POST':
        original_url = request.POST.get('original_url', '').strip()
        if not original_url:
            return render(request, 'home.html', {
                'error': 'Please enter a valid URL.'
            })

        short_code = generate_short_code()
        while URL.objects.filter(short_code=short_code).exists():
            short_code = generate_short_code()

        url_obj = URL(original_url=original_url, short_code=short_code)
        url_obj.save()

        full_short_url = request.build_absolute_uri(f'/{short_code}')
        return render(request, 'home.html', {
            'short_url': full_short_url
        })

    return render(request, 'home.html')

def redirect_url(request, code):
    url_obj = get_object_or_404(URL, short_code=code)
    return redirect(url_obj.original_url)






