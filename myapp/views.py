from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required

from .forms import CustomUserCreationForm, RequestForm
from .models import UserProfile, Request


def home(request):
    return render(request, "home.html")


@login_required
def profile(request):
    user_requests = Request.objects.filter(user=request.user)
    return render(request, "profile.html", {"user_requests": user_requests})


def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            UserProfile.objects.create(
                user=user,
                fio=form.cleaned_data["fio"],
                phone=form.cleaned_data["phone"],
            )

            login(request, user)
            username = form.cleaned_data.get("username")
            messages.success(
                request,
                f"Добро пожаловать {username}! Вы успешно зарегистрировались и вошли в систему.",
            )
            return redirect("home")
    else:
        form = CustomUserCreationForm()
    return render(request, "register.html", {"form": form})


@login_required
def create_request(request):
    if request.method == "POST":
        form = RequestForm(request.POST)
        if form.is_valid():
            request_obj = form.save(commit=False)
            request_obj.user = request.user
            request_obj.save()
            messages.success(request, "Ваша заявка успешно создана!")
            return redirect("profile")
    else:
        form = RequestForm()
    return render(request, "create_request.html", {"form": form})


@login_required
def update_request_status(request, request_id):
    # Только для администраторов (is_staff = True)
    if not request.user.is_staff:
        messages.error(request, "У вас нет доступа к этому действию")
        return redirect("home")

    request_obj = get_object_or_404(Request, id=request_id)

    if request.method == "POST":
        new_status = request.POST.get("status")
        if new_status in dict(Request.STATUS_CHOICES):
            request_obj.status = new_status
            request_obj.save()
            messages.success(request, f"Статус заявки изменен на '{request_obj.get_status_display()}'")

    return redirect("profile")