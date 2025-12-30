from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.db.models import Q, Sum
from .models import Coffee, Cart, Order, OrderItem

def home(request):
    """Home page with all coffees"""
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    
    coffees = Coffee.objects.filter(is_available=True)
    
    if query:
        coffees = coffees.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    
    if category:
        coffees = coffees.filter(category=category)
    
    categories = Coffee.objects.values_list('category', flat=True).distinct()
    
    context = {
        'coffees': coffees,
        'query': query,
        'selected_category': category,
        'categories': categories,
    }
    return render(request, 'cafe/home.html', context)


def coffee_detail(request, pk):
    """Coffee detail page"""
    coffee = get_object_or_404(Coffee, pk=pk)
    return render(request, 'cafe/coffee_detail.html', {'coffee': coffee})


def register_view(request):
    """User registration"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'cafe/register.html', {'form': form})


def login_view(request):
    """User login"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
    else:
        form = AuthenticationForm()
    
    return render(request, 'cafe/login.html', {'form': form})


def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')


@login_required
def add_to_cart(request, pk):
    """Add coffee to cart"""
    coffee = get_object_or_404(Coffee, pk=pk)
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        coffee=coffee,
        defaults={'quantity': 1}
    )
    
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    messages.success(request, f'{coffee.name} added to cart!')
    return redirect('home')


@login_required
def cart_view(request):
    """View cart"""
    cart_items = Cart.objects.filter(user=request.user).select_related('coffee')
    total = sum(item.get_total_price() for item in cart_items)
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'cafe/cart.html', context)


@login_required
def update_cart(request, pk):
    """Update cart item quantity"""
    cart_item = get_object_or_404(Cart, pk=pk, user=request.user)
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'increase':
            cart_item.quantity += 1
            cart_item.save()
        elif action == 'decrease':
            if cart_item.quantity > 1:
                cart_item.quantity -= 1
                cart_item.save()
            else:
                cart_item.delete()
                messages.success(request, 'Item removed from cart!')
                return redirect('cart')
    
    return redirect('cart')


@login_required
def remove_from_cart(request, pk):
    """Remove item from cart"""
    cart_item = get_object_or_404(Cart, pk=pk, user=request.user)
    cart_item.delete()
    messages.success(request, 'Item removed from cart!')
    return redirect('cart')


@login_required
def checkout(request):
    """Checkout and create order"""
    cart_items = Cart.objects.filter(user=request.user).select_related('coffee')
    
    if not cart_items:
        messages.warning(request, 'Your cart is empty!')
        return redirect('cart')
    
    total = sum(item.get_total_price() for item in cart_items)
    
    # Create order
    order = Order.objects.create(
        user=request.user,
        total_amount=total
    )
    
    # Create order items
    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            coffee=item.coffee,
            quantity=item.quantity,
            price=item.coffee.price
        )
    
    # Clear cart
    cart_items.delete()
    
    messages.success(request, f'Order #{order.id} placed successfully!')
    return redirect('order_history')


@login_required
def order_history(request):
    """View order history"""
    orders = Order.objects.filter(user=request.user).prefetch_related('items__coffee')
    return render(request, 'cafe/order_history.html', {'orders': orders})