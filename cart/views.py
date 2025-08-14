from django.shortcuts import render,get_object_or_404,redirect
from codeapp.models import Product

# Create your views here.
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'image': product.images.url if product.images else '',
            'price': float(product.price),
            'quantity': 1
        }

    request.session['cart'] = cart
    return redirect('view_cart')


#  view cart items
def view_cart(request):
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values())
    total = sum(item['price'] * item['quantity'] for item in cart.values())
    return render(request, 'cart_detail.html', {'cart': cart, 'total': total,'cart_count': cart_count})


# remove cart items
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
    return redirect('view_cart')