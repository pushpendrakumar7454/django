from django.shortcuts import render,redirect
from .forms import RegisterationForm
from .models import Account
from django.contrib import messages,auth
from django.contrib.auth.decorators import login_required
from carts.views import __cart_id
from carts.models import Cart,CartItem
import requests




def register(request):
    if request.method == "POST":
        form = RegisterationForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            email = form.cleaned_data['email']
            phone_number = form.cleaned_data['phone_number']
            password = form.cleaned_data['password']

            username = email.split("@")[0]

            user = Account.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                email=email,
                username=username,
                password=password,
                phone_number=phone_number,
            )
            user.phone_number = phone_number
            user.save()
            messages.success(request,"Registration succesfull")
            return redirect('register')

    else:
        form = RegisterationForm()

    context = {
        'form': form
    }
    return render(request, 'accounts/register.html', context)
        
def login_page(request):
    if request.method=="POST":
        email=request.POST.get('email')
        password=request.POST.get('password')
        user=auth.authenticate(email=email,password=password)
        if user is not None:
            try:    
                cart = Cart.objects.get(cart_id=__cart_id(request))
                is_cart_item_existes = CartItem.objects.filter(cart=cart).exists()
                if is_cart_item_existes:
                    cart_item = CartItem.objects.filter(cart=cart)
                    for item in cart_item:
                        item.user = user
                        item.save()
            except:
                pass    
            auth.login(request,user)
            messages.success(request,'You are now loggged in..')
            url=request.META.get('HTTP_REFERER')
            try:
                query=requests.utils.urlparse(url).query
                params=dict(x.split('=') for x in query.split('&'))                    
                if 'next' in params:
                    nextPage=params['next']
                    return redirect (nextPage)    
            except:
                 return redirect('dashboard')   
        else:
            messages.error(request,'Invalid login createncial')
            return redirect('login')
    return render(request,'accounts/login.html')

@login_required(login_url='login')
def logout_page(request):
    auth.logout(request)
    messages.success(request, 'You are logged out.')
    return redirect('login')
@login_required(login_url='login')
def dashboard(request):
    return render(request,'accounts/dashboard.html')
    


    