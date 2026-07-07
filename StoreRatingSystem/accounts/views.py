from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect,get_object_or_404

from django.contrib.auth import authenticate, login, logout
from .models import User, Store, Rating
from .forms import UserRegisterForm, StoreForm, RatingForm
from django.db.models import Q, Avg
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def home(request):
    return render(request, 'home.html')

def signup(request):

    if request.method == 'POST':

        form = UserRegisterForm(request.POST)

        if form.is_valid():
            form.save()
            print("User saved successfully")
            return redirect('login')
        else:
            print(form.errors)

    else:
        form = UserRegisterForm()

    return render(request, 'signup.html', {'form': form})


def user_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user is not None:

            login(request, user)

            if user.role == "admin":
                return redirect('admin_dashboard')

            elif user.role == "owner":
                return redirect('owner_dashboard')

            else:
                return redirect('user_dashboard')

        else:
            return render(request,'login.html')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('home')


def admin_dashboard(request):
    total_users = User.objects.count()
    total_stores = Store.objects.count()
    total_ratings = Rating.objects.count()

    context = {
        'total_users': total_users,
        'total_stores': total_stores,
        'total_ratings': total_ratings,
    }

    return render(request, 'admin_dashboard.html', context)

def add_store(request):

    if request.method == "POST":

        form = StoreForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')

    else:
        form = StoreForm()

    return render(request, 'add_store.html', {'form': form})



def store_list(request):
    search = request.GET.get('search')

    if search:
        stores = Store.objects.filter(
            Q(name__icontains=search) |
            Q(address__icontains=search)
        )
    else:
        stores = Store.objects.all()

    for store in stores:
        store.average_rating = Rating.objects.filter(
            store=store
        ).aggregate(
            Avg('rating')
        )['rating__avg']

    context = {
        'stores': stores
    }

    return render(request, 'store_list.html', context)


@login_required
def rate_store(request, store_id):
    store = get_object_or_404(Store, id=store_id)

    rating = Rating.objects.filter(
        user=request.user,
        store=store
    ).first()

    if request.method == "POST":
        form = RatingForm(request.POST, instance=rating)

        if form.is_valid():
            new_rating = form.save(commit=False)
            new_rating.user = request.user
            new_rating.store = store
            new_rating.save()

            return redirect('user_dashboard')

    else:
        form = RatingForm(instance=rating)

    return render(request, 'rate_store.html', {
        'form': form,
        'store': store
    })






from django.db.models import Avg

@login_required
def owner_dashboard(request):

    # Get all stores of the logged-in owner
    stores = Store.objects.filter(owner=request.user)

    # Calculate average rating for each store
    for store in stores:
        store.average_rating = Rating.objects.filter(
            store=store
        ).aggregate(
            Avg('rating')
        )['rating__avg']

    # Send stores to the template
    context = {
        'stores': stores
    }

    return render(request, 'owner_dashboard.html', context)

@login_required
def user_dashboard(request):

    stores = Store.objects.all()

    for store in stores:
        store.average_rating = Rating.objects.filter(
            store=store
        ).aggregate(
            Avg('rating')
        )['rating__avg']

    context = {
        'stores': stores
    }

    return render(request, 'user_dashboard.html', context)