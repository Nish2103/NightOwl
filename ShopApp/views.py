from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Category, Cart, CartItem, Order, OrderItem


def home(request):
    featured = Product.objects.filter(is_featured=True)[:6]
    categories = Category.objects.all()
    return render(request, 'home.html', {'featured': featured, 'categories': categories})


def shop(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    category_slug = request.GET.get('category')
    search_query = request.GET.get('q', '')

    if category_slug:
        products = products.filter(category__slug=category_slug)
    if search_query:
        products = products.filter(name__icontains=search_query)

    return render(request, 'shop.html', {
        'products': products,
        'categories': categories,
        'selected_category': category_slug,
        'search_query': search_query,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    related = Product.objects.filter(category=product.category).exclude(pk=pk)[:4]
    return render(request, 'product_detail.html', {'product': product, 'related': related})


@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    size = request.POST.get('size', 'M')
    quantity = int(request.POST.get('quantity', 1))

    cart, created = Cart.objects.get_or_create(user=request.user)
    item, item_created = CartItem.objects.get_or_create(cart=cart, product=product, size=size)

    if not item_created:
        item.quantity += quantity
    else:
        item.quantity = quantity
    item.save()

    messages.success(request, f'"{product.name}" added to cart!')
    return redirect('cart')


@login_required
def cart_view(request):
    try:
        cart = Cart.objects.get(user=request.user)
        items = cart.cartitem_set.all()
    except Cart.DoesNotExist:
        cart = None
        items = []
    return render(request, 'cart.html', {'cart': cart, 'items': items})


@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    messages.success(request, "Item removed from cart.")
    return redirect('cart')


@login_required
def checkout(request):
    try:
        cart = Cart.objects.get(user=request.user)
        items = cart.cartitem_set.all()
    except Cart.DoesNotExist:
        messages.error(request, "Your cart is empty!")
        return redirect('shop')

    if not items.exists():
        messages.error(request, "Your cart is empty!")
        return redirect('shop')

    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            pincode=request.POST.get('pincode'),
            total_price=cart.get_total(),
        )

        for item in items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                size=item.size,
                price=item.product.price,
            )

        cart.cartitem_set.all().delete()
        messages.success(request, f"Order #{order.id} placed successfully! 🎉")
        return redirect('order_success', order_id=order.id)

    return render(request, 'checkout.html', {'cart': cart, 'items': items})


@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'order_success.html', {'order': order})


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'my_orders.html', {'orders': orders})
