from django import forms

from .models import JoinSubmission


class JoinSubmissionForm(forms.ModelForm):
    """Validate course-interest submissions using the stored field definitions."""

    class Meta:
        model = JoinSubmission
        fields = [
            "full_name", "email", "phone", "course", "qualification",
            "skills", "linkedin", "message",
        ]
