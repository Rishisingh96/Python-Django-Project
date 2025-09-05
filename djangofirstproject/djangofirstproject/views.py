from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UsersForm, SignUpForm, LoginForm, UserProfileForm, UserUpdateForm
from .models import UserProfile
from moves.models import Movie
from django.core.paginator import Paginator


# def home(request):
#     MovieData = Movie.objects.all()
#     for a in MovieData:
#         print(a.poster)
#     print(Movie)
#     data = {
#         'title':'Home Page',
#         'rishi':"Welcome to rishi app",
#         # 'list' : ['Java', 'python', "Django", 'spring'],
#         'numbers' : [10,30,50,70,80,100],
#         'student_details':[
#             {'name':'Rishi singh','phone':7800017055},
#             {'name':'Saloni','phone':7725885515},
#         ]
#     }
#     return render(request, "index.html", data)

def home(request):
    return render(request, "home.html")


def movies(request):
    # movieData = Movie.objects.all() # all data
    movieData = Movie.objects.all().order_by('title') # order by title
    # movieData = Movie.objects.all().order_by('-title') # order by title in reverse order
    # movieData = Movie.objects.all().order_by('-title')[:2] # order by title in reverse order and limit 2
    # movieData = Movie.objects.all().order_by('-title')[2:4] # order by title in reverse order and limit 2

    # Pagination apply
    paginator = Paginator(movieData,2)
    page_number = request.GET.get('page')
    MovieDataFinal = paginator.get_page(page_number)


    data = {
        # 'movieData' : movieData
        'movieData' : MovieDataFinal,

    }
    return render(request, "movies.html", data)

# def movie_detail(request, movie_id):
def movie_detail(request, slug):
    # movie = Movie.objects.filter(id=movie_id).first()
    movie = Movie.objects.filter(movie_slug=slug).first()
    if not movie:
        return HttpResponse("Movie not found", status=404)
    return render(request, "movie_detail.html", {"movie": movie})

def theatres(request):
    return render(request, "theatres.html")

def booking(request):
    return render(request, "booking.html")

# djangofirstproject/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from moves.forms import MovieForm  # <-- import form
from moves.models import Movie

def adminmove(request):
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "🎉 Movie added successfully!")
            return redirect('adminmovesave')  # Same page redirect
    else:
        form = MovieForm()

    context = {
        'form': form
    }
    return render(request, "Admin_movesave.html", context)


def signup_login(request):
    signup_form = SignUpForm()
    login_form = LoginForm()
    
    if request.method == 'POST':
        if 'signup' in request.POST:
            signup_form = SignUpForm(request.POST)
            if signup_form.is_valid():
                user = signup_form.save()
                username = signup_form.cleaned_data.get('username')
                messages.success(request, f'Account created for {username}! You can now log in.')
                return redirect('signup_login')
        
        elif 'login' in request.POST:
            login_form = LoginForm(request, data=request.POST)
            if login_form.is_valid():
                username = login_form.cleaned_data.get('username')
                password = login_form.cleaned_data.get('password')
                user = authenticate(username=username, password=password)
                if user is not None:
                    login(request, user)
                    messages.success(request, f'Welcome back, {user.first_name}!')
                    return redirect('profile')
    
    context = {
        'signup_form': signup_form,
        'login_form': login_form
    }
    return render(request, "signup_login.html", context)

def user_signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('signup_login')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                next_page = request.GET.get('next')
                return redirect(next_page) if next_page else redirect('profile')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully!')
    return redirect('home')

@login_required
def profile(request):
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    context = {
        'user': request.user,
        'profile': profile
    }
    return render(request, 'profile.html', context)

@login_required
def edit_profile(request):
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = UserProfileForm(instance=profile)
    
    context = {
        'user_form': user_form,
        'profile_form': profile_form
    }
    return render(request, 'edit_profile.html', context)

def Thankyou(request):
    if request.method == "GET":
        output  =request.GET.get('output')
    return render(request, "Thankyou.html")

def calculator(request):
    result = None
    if request.method == "POST":
        try:
            num1 = float(request.POST.get("num1"))
            num2 = float(request.POST.get("num2"))
            operation = request.POST.get("operation")

            if operation == "add":
                result = num1 + num2
            elif operation == "sub":
                result = num1 - num2
            elif operation == "mul":
                result = num1 * num2
            elif operation == "div":
                if num2 != 0:
                    result = num1 / num2
                else:
                    result = "Error: Division by zero"
                    
        except ValueError:
            result = "Invalid input"

    return render(request, "calculator.html", {"result": result})


# Get Method data from form

# def userform(request):
#     finalans = 0
#     try:
#         # n1 = int(request.GET['val1'])
#         # n2 = int(request.GET['val2'])
#         n1 = int(request.GET.get('val1'))
#         n2 = int(request.GET.get('val2'))
#         # print(n1+n2)
#         finalans = n1 + n2
        
#     except:
#         pass
#     return render(request, "userform.html",{'output':finalans})


# Post Method Use  and Redirect 
'''
def userform(request):
    finalans = 0
    data = {}
    try:
        if request.method == "POST":
        # n1 = int(request.GET['val1'])
        # n2 = int(request.GET['val2'])
            n1 = int(request.POST.get('val1'))
            n2 = int(request.POST.get('val2'))
        finalans = n1 + n2
        data = {
            'n1':n1,
            'n2':n2,
            'output':finalans
        }
        
        url = "/thankyou/?output={}".format(finalans)
        return HttpResponseRedirect(url)
        # return HttpResponseRedirect('/thankyou/')
        
    except:
        pass
    # return render(request, "userform.html",{'output':finalans})
    return render(request, "userform.html",data)
'''

def userForm(request):
    submitted_data = None  # Store submitted form data

    if request.method == "POST":
        form = UsersForm(request.POST)
        if form.is_valid():
            # Get cleaned form data
            submitted_data = form.cleaned_data

            # Example: Redirect to a thank you page with query params
            return redirect(f"/thankyou/?name={submitted_data['first_name']}")
    else:
        form = UsersForm()

    return render(request, "userform.html", {"form": form, "submitted_data": submitted_data})

# Post Method Use
def submitform(request):
    try:
        if request.method == "POST":
            n1 = int(request.POST.get('val1'))
            n2 = int(request.POST.get('val2'))
            finalans = n1 + n2
            data = {
                'n1':n1,
                'n2':n2,
                'output':finalans
            }
        
        
        return HttpResponse(finalans) 
    except:
        pass
 

# def home(request):
#     return render(request, "index.html")


# def aboutUs(request):
#     return HttpResponse("Welcome to first Django app...")

# def course(request):
#     return HttpResponse("Welcome to Rishi Code")

# def courseDetails(request, courseid):
#     return HttpResponse(courseid)

