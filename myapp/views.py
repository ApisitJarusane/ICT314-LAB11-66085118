# myapp/views.py
from django.shortcuts import render, redirect, get_object_or_404
from myapp.models import Person


def index(request):
    all_person = Person.objects.all()
    return render(request, "index.html", {"all_person": all_person})


def about(request):
    return render(request, "about.html")


def form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        gender = request.POST.get("gender")
        phone = request.POST.get("phone")

        Person.objects.create(
            name=name,
            age=age,
            gender=gender,
            phone=phone
        )

        return redirect("home")   # ใช้ name ดีกว่า "/"
    else:
        return render(request, "form.html")


# ✅ ต้องอยู่นอก form
def edit(request, id):
    person = get_object_or_404(Person, id=id)

    if request.method == "POST":
        person.name = request.POST.get("name")
        person.age = request.POST.get("age")
        person.gender = request.POST.get("gender")
        person.phone = request.POST.get("phone")
        person.save()
        return redirect("home")

    return render(request, "edit.html", {"person": person})


def delete(request, id):
    person = get_object_or_404(Person, id=id)
    person.delete()
    return redirect("home")