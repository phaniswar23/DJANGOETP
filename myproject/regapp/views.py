from django.shortcuts import render, redirect, get_object_or_404,HttpResponse
from .models import Workshop, Participant
from .forms import ParticipantForm



def workshop_list(request):
    workshops = Workshop.objects.all()

    return render(request, 'workshop_list.html', {'workshops': workshops})

def add_workshops(request):
    workshops = [
        {"name": "Workshop 1", "venue": "Venue A", "seats_available": 30},
        {"name": "Workshop 2", "venue": "Venue B", "seats_available": 25},
        {"name": "Workshop 3", "venue": "Venue C", "seats_available": 20},
        {"name": "Workshop 4", "venue": "Venue D", "seats_available": 15},
        {"name": "Workshop 5", "venue": "Venue E", "seats_available": 10},
    ]

    for workshop_data in workshops:
        Workshop.objects.create(**workshop_data)

    return HttpResponse("Five workshops added successfully!")

def register(request, workshop_id):

    workshop = get_object_or_404(Workshop, id=workshop_id)

    if request.method == 'POST':
        form = ParticipantForm(request.POST)

        if form.is_valid():
            participant = form.save()
            participant.workshop = workshop
            participant.save()

            return redirect('confirmation',participant_id=participant.id)

    else:
        form = ParticipantForm()

    return render(request, 'registration.html', {'form': form,'workshop': workshop})


def confirmation(request, participant_id):

    participant = get_object_or_404(Participant,id=participant_id)

    return render(request, 'confirmation.html', {'participant': participant})

