from django.shortcuts import render, redirect
from .models import Note

# Display all notes (GET)
def notes_list(request):
    notes = Note.objects.all()
    return render(request, 'notes/list.html', {'notes': notes})

# Add a new note (GET + POST)
def add_note(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        Note.objects.create(title=title, content=content)
        return redirect('notes_list')  # Redirect back to notes list

    return render(request, 'notes/add.html')