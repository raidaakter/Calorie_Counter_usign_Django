from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from Calorie_counter_App.models import *
from Calorie_counter_App.forms import *


# Authentication_Views--------------------


def registerPage(request):

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")

        if password == confirm_password:
            user = UserModel.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                password=password,
            )
            UserprofileModel.objects.create(
                user=user,
            )
            return redirect("loginPage")
    return render(request, "auth/registerPage.html")


def loginPage(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("dashboard")
    return render(request, "auth/loginPage.html")


def logoutpage(request):
    logout(request)
    return redirect("loginPage")


@login_required
def dashboard(request):
    profile = UserprofileModel.objects.get(user=request.user)

    # today consumes
    today = timezone.now().date()
    today_consume_items = DailyCaloryConsume.objects.filter(user=request.user, date=today)

    # BMR
    if profile.gender == "male":
        calory_required = (
            66.47
            + (13.75 * profile.weight)
            + (5.003 * profile.height)
            - (6.755 * profile.age)
        )
    else:
        calory_required = (
            0655.1
            + (9.563 * profile.weight)
            + (1.850 * profile.height)
            - (4.676 * profile.age)
        )

    calory_consumed = sum(consume.calorie_consumed for consume in today_consume_items)

    calory_left = calory_required - calory_consumed

    context = {
        "today_consume_items": today_consume_items,
        "calory_required": round(calory_required, 2),
        "calory_consumed": round(calory_consumed, 2),
        "calory_needed": round(calory_left, 2),
    }
    return render(request, "profile/dashboard.html", context)


@login_required
def profilepage(request):
    profile = UserprofileModel.objects.get(user=request.user)
    context = {"profile": profile}
    return render(request, "profile/profilepage.html", context)


@login_required
def update_Profile(request):
    current_user = request.user
    user_data = UserprofileModel.objects.get(user=current_user)

    if request.method == "POST":
        form = UserProfileForm(request.POST)
        if form.is_valid():
            cleaned_data = form.cleaned_data
            user_data.user.first_name = cleaned_data["first_name"]
            user_data.user.last_name = cleaned_data["last_name"]
            user_data.user.save()

            user_data.age = cleaned_data["age"]
            user_data.gender = cleaned_data["gender"]
            user_data.height = cleaned_data["height"]
            user_data.weight = cleaned_data["weight"]
            user_data.save()

            return redirect("profilepage")
    else:
        form = UserProfileForm(
            initial={
                "first_name": user_data.user.first_name,
                "last_name": user_data.user.last_name,
                "age": user_data.age,
                "gender": user_data.gender,
                "height": user_data.height,
                "weight": user_data.weight,
            }
        )

    context = {"profile_form": form}

    return render(request, "profile/update_Profile.html", context)


@login_required
def add_calorie(request):
    if request.method == "POST":
        form = CalorieCountForm(request.POST)
        if form.is_valid():
            calorie = form.save(commit=False)
            calorie.user = request.user
            calorie.save()
            return redirect("dashboard")
    else:
        form = CalorieCountForm()

    context = {"calorie_form": form}

    return render(request, "profile/add_calorie.html", context)



def edit_calorie(request, pk):
        calorie = DailyCaloryConsume.objects.get(pk=pk, user=request.user)

        if request.method == "POST":
            form = CalorieCountForm(request.POST, instance=calorie)
            if form.is_valid():
                form.save()
                return redirect("dashboard")
        else:
            form = CalorieCountForm(instance=calorie)

        context = {"calorie_form": form}
        return render(request, "profile/edit_calorie.html", context)


@login_required
def delete_calorie(request, pk):
    DailyCaloryConsume.objects.get(pk=pk, user=request.user).delete()
    return redirect("dashboard")
