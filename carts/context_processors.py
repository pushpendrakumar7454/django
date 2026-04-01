from .models import Cart, CartItem
from .views import __cart_id

def counter(request):
    cart_count = 0

    if 'admin' in request.path:
        return {}

    try:
        if request.user.is_authenticated:
            # Logged in user cart
            cart_items = CartItem.objects.filter(user=request.user)
        else:
            # Session cart
            cart = Cart.objects.get(cart_id=__cart_id(request))
            cart_items = CartItem.objects.filter(cart=cart)

        for cart_item in cart_items:
            cart_count += cart_item.quantity

    except Cart.DoesNotExist:
        cart_count = 0

    return dict(cart_count=cart_count)      
            