from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Notes
from .forms import NoteForm
# Create your views here.
def add_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('all_notes')
    else:
        form = NoteForm()
    data = {'form': form}
    return render(request, "notesapp/add_note.html", data)

def notes_list(request):
    all_notes = Notes.objects.all().order_by('-date_at_created', '-id')
    data = {
                    "all_notes": all_notes,
                    "title": "All Notes"
    }
    return render(request,"notesapp/notes_list.html",data)

def home(request):
    data = {
        'name' : "Vanshaj"
    }
    return render(request,'notesapp/index.html',data)


def create_note(request):
    Notes.objects.create(
        note_name = "Vanshaj",
        note_content = "I am a Boy"
    )
    all_notes = Notes.objects.all().order_by('-date_at_created','-id')
    return render(request, "notesapp/notes_list.html", {"all_notes": all_notes, "title": "All Notes"})


def delete_note(request, pk):
    note = get_object_or_404(Notes, pk=pk)
    note.delete()
    all_notes = Notes.objects.all().order_by('-date_at_created', '-id')
    return render(request, "notesapp/notes_list.html", {"all_notes": all_notes, "title": "All Notes"})

def note_detail(request, pk):
    note = get_object_or_404(
        Notes,
        pk=pk
    )

    return render(
        request,
        "notesapp/note_detail.html",
        {
            "note": note
        }
    )