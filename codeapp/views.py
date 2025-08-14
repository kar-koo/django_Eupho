from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from codeapp.models import Spotlight,Category,Product,Limlight
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.db.models import Q

def home(request):
    spotlight = Spotlight.objects.all()
    limlight = Limlight.objects.all()
    return render(request, 'index.html', {'spotlight': spotlight, 'limlight': limlight})


def category(request, foo):
    category = get_object_or_404(Category, name=foo)
    products = Product.objects.filter(category=category)
    return render(request, 'category.html', {'products': products, 'category': category})

def product(request, pk):
    product = get_object_or_404(Product, id=pk)
    category = product.category
    related_products = Product.objects.filter(category=category).exclude(id=pk)
    return render(request, "product.html", {'products': product, 'prod': related_products})


def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('login')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('register')

        user = User.objects.create_user(username=username, password=password)
        user.save()
        messages.success(request, "Account created successfully.")
        return redirect('login')

    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  
        else:
            messages.error(request, "Invalid credentials.")
            return redirect('register')

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

def log(request):
    return render(request,'logout.html')




def home_view(request):
    return render(request, 'codeapp/index.html')

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'codeapp/dashboard.html')
  
#   serch

def search(request):
    query = request.GET.get('q', '')
    results = Product.objects.filter(
        Q(name__icontains=query) | 
        Q(description__icontains=query) | 
        Q(category__name__icontains=query)
    )
    return render(request, 'search.html', {'results': results})




# wishlist

from decimal import Decimal

def add_to_wishlist(request, product_id):
    product = Product.objects.get(id=product_id)
    wishlist = request.session.get('wishlist', {})
    wishlist[str(product_id)] = {
        'id': product.id,
        'name': product.name,
        'brand': product.description,
        'price': float(product.price),
        'image': product.images.url if product.images else '',
    }
    request.session['wishlist'] = wishlist
    return redirect('wishlist_view')  # this is correct

def view_wishlist(request):
    wishlist = request.session.get('wishlist', {})
    wishlist_count = len(wishlist)
    return render(request, 'wishlist.html', {
        'wishlist_items': wishlist.items(),  # use .items() in template
        'wishlist_count': wishlist_count,
    })

def remove_from_wishlist(request, product_id):
    wishlist = request.session.get('wishlist', {})
    pid = str(product_id)
    if pid in wishlist:
        del wishlist[pid]
        request.session['wishlist'] = wishlist
        request.session.modified = True
    return redirect('wishlist_view')  # <-- was incorrect before






