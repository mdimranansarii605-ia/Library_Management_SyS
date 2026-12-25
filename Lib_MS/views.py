from django.contrib.auth import authenticate,login,logout
from django.shortcuts import render,redirect
from Lib_MS.models import Book
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required,user_passes_test
from django.shortcuts import get_object_or_404
from django.db.models import Sum
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
# Create your views here.
@login_required(login_url='login')
def index(request):

    total_books = Book.objects.count()

    total_copies = Book.objects.aggregate(Sum('copies'))['copies__sum'] or 0

    total_authors = Book.objects.values('aname').distinct().count()

    total_users = User.objects.filter(is_superuser=False).count()

    context = {
        'total_books': total_books,
        'total_copies': total_copies,
        'total_authors': total_authors,
        'total_users': total_users
    }

    return render(request, "base.html", context)
def addbook_home(request):
    response = render(request, "Addbook_temp.html")
    return response

@login_required(login_url='login')
@user_passes_test(lambda user: user.is_superuser, login_url='/')
def add(request):
    bname=request.POST.get('bname')
    aname=request.POST.get('aname')
    price=float(request.POST.get('price'))
    copies=int(request.POST.get('copies'))
    Book.objects.create(bname=bname,aname=aname,price=price,copies=copies)
    response=render(request,"base.html", context={'msg':'Book Added'})
    messages.success(request, "Book Added Successfully")
    return redirect('/')

@login_required(login_url='login')
def listbook(request):
    qs=Book.objects.all()
    response=render(request,"Listbook_temp.html",context={'qs':qs})
    return response

@login_required(login_url='login')
@user_passes_test(lambda user: user.is_superuser, login_url='/')
@require_POST
def deletebook(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()

    messages.success(request, "Book Deleted Successfully")

    return redirect('/')

@login_required(login_url='login')
@user_passes_test(lambda user: user.is_superuser, login_url='/')
def editbookhome(request,id):
    b=Book.objects.get(id=id)

    response=render(request,"editbookhome.html",context={'b':b})

    return response

@login_required(login_url='login')
@user_passes_test(lambda user: user.is_superuser, login_url='/')
def updatebook(request,id):
    if request.method=="POST":
        
        bname=request.POST.get('bname')
        aname=request.POST.get('aname')
        price=float(request.POST.get('price')) 
        copies=int(request.POST.get('copies'))
        Book.objects.filter(id=id).update (bname=bname,aname=aname,price=price,copies=copies)
        messages.success(request, "Book Added Successfully")
        return redirect('/')
    return redirect('/listbook_home/')


@login_required(login_url='login')
def searchbook_home(request):
    response=render(request,"searchbook.html")
    return response

@login_required(login_url='login')
def searchbook(request):
    bname=request.GET.get('bname','').strip()
    qs=Book.objects.filter(bname__icontains=bname)
    response=render(request,"listbook_temp.html",context={'qs':qs})
    return response

@login_required(login_url='login')
@user_passes_test(lambda user: user.is_superuser, login_url='/')
def updatebook_home(request):
    qs=Book.objects.all()

    if request.method=="POST":
        id=request.POST.get('id')

        if Book.objects.filter(id=id).exists():
            return redirect(f'/editbookhome/{id}/')

        return render(request,"Listbook_temp.html",
                      {'qs':qs,'update_mode':True,
                       'msg':'Book not found'})

    return render(request,"Listbook_temp.html",
                  {'qs':qs,'update_mode':True})

def login_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request,
                            username=username,
                            password=password)

        if user is not None:
            login(request, user)
            return redirect("/")

        else:
            return render(request, "login.html",
                          {"msg": "Invalid username or password"})

    return render(request, "login.html")

@require_POST
def logout_view(request):
    logout(request)
    return redirect('login')


def signup_view(request):

    if request.method == "POST":

        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        # Check empty fields
        if not all([username, email, password, confirm_password]):
            return render(request, "signup.html",
                          {"msg": "All fields are required"})

        # Check username
        if User.objects.filter(username=username).exists():
            return render(request, "signup.html",
                          {"msg": "Username already exists"})

        # Check valid email
        try:
            validate_email(email)
        except ValidationError:
            return render(request, "signup.html",
                          {"msg": "Enter a valid email address"})

        # Check duplicate email
        if User.objects.filter(email__iexact=email).exists():
            return render(request, "signup.html",
                          {"msg": "Email already registered"})

        # Check password matching
        if password != confirm_password:
            return render(request, "signup.html",
                          {"msg": "Passwords do not match"})

        # Check password strength
        try:
            validate_password(
                password,
                user=User(username=username, email=email)
            )
        except ValidationError as e:
            return render(request, "signup.html",
                          {"msg": e.messages[0]})

        # Create user
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, "signup.html")
 
