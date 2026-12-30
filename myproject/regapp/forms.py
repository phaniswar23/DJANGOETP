from django import forms
from .models import Workshop, Participant


class WorkshopForm(forms.ModelForm):

    class Meta:
        model = Workshop
        fields = ['name', 'venue', 'seats_available']


class ParticipantForm(forms.ModelForm):

    class Meta:
        model = Participant
        fields = ['participant_name', 'email']










    def clean_participant_name(self):
        name = self.cleaned_data['participant_name']


        if len(name.strip()) < 3:
            raise forms.ValidationError(
                "Name must contain at least 3 characters."
            )

        return name.strip()

    def clean_email(self):
        email = self.cleaned_data['email']

        if Participant.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "This email is already registered."
            )

        return email