from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth.decorators import login_required
from datetime import datetime
from django.shortcuts import render, redirect
from django.db import connection
from .models import Note

# Create your views here.
@login_required
def index(request):
    notes = Note.objects.filter(owner=request.user)
    return render(request, "notes/index.html", {"notes": notes})

def register(request):
    error = None

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            error = "Username and password are required."
        elif User.objects.filter(username=username).exists():
            error = "Username is already taken."
        else:
            try:
                validate_password(password, user=User(username=username))
                user = User.objects.create_user(username=username, password=password)
                login(request, user)
                return redirect("index")
            except ValidationError as e:
                error = " ".join(e.messages)

    return render(request, "notes/register.html", {"error": error})

@login_required
def add_note(request):
    error = None

    if request.method == "POST":
        content = request.POST.get("content", "").strip()

        if not content:
            error = "Note content is required."
        else:
            Note.objects.create(owner=request.user, content=content)
            return redirect("index")

    return render(request, "notes/add_note.html", {"error": error})


@login_required
def note_detail(request, note_id):
    note = Note.objects.get(pk=note_id)

    # vulnerability: broken access control, anyone logged in can read any note by changing note_id
    # fix: check that the note belongs to the logged in user
    # if note.owner != request.user:
    #     raise PermissionDenied

    return render(request, "notes/note_detail.html", {"note": note})

@login_required
def search(request):
    q = request.GET.get("q", "")
    results = []

    if q:
        cursor = connection.cursor()

        # vulnerability: sql injection, query built with string concatenation
        # fix: cursor.execute("SELECT id, content FROM notes_note WHERE owner_id = %s AND content LIKE %s", [request.user.id, '%' + q + '%'])
        cursor.execute(
            "SELECT id, content FROM notes_note WHERE owner_id = "
            + str(request.user.id)
            + " AND content LIKE '%"
            + q
            + "%'"
        )
        results = cursor.fetchall()

    return render(request, "notes/search.html", {"results": results, "q": q})

@login_required
def delete_note(request, note_id):
    note = Note.objects.get(pk=note_id)

    if note.owner == request.user:
        # vulnerability: deletes on GET, csrf protection does not cover GET requests
        # fix: only delete when request.method == "POST", and submit the delete via a form with {% csrf_token %}
        note.delete()

    return redirect("index")