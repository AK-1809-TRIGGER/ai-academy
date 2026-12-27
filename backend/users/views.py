# from django.conf import settings
from .serializers import PreregisterSerializer, FinishRegistrationSerializer
from allauth.account.models import EmailAddress
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from dj_rest_auth.views import LoginView as RestAuthLoginView
# from dj_rest_auth.views import LogoutView
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json
from .forms import JoinSubmissionForm

@csrf_exempt  # Public interest form; production needs abuse protection.
def join_submit(request):
    if request.method != "POST":
        response = JsonResponse({"error": "Only POST is supported."}, status=405)
        response["Allow"] = "POST"
        return response
    if request.content_type != "application/json":
        return JsonResponse({"error": "Use application/json."}, status=415)

    try:
        data = json.loads(request.body)
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"error": "Invalid JSON."}, status=400)
    if not isinstance(data, dict):
        return JsonResponse({"error": "Expected a JSON object."}, status=400)

    field_names = {
        "fullName": "full_name",
        "email": "email",
        "phone": "phone",
        "course": "course",
        "qualification": "qualification",
        "skills": "skills",
        "linkedin": "linkedin",
        "message": "message",
    }
    payload = {}
    for api_name, form_name in field_names.items():
        value = data.get(api_name, "")
        if not isinstance(value, str):
            return JsonResponse(
                {"error": f"{api_name} must be a string."}, status=400
            )
        payload[form_name] = value

    form = JoinSubmissionForm(payload)
    if not form.is_valid():
        # Return field names only; never echo personal form values.
        return JsonResponse(
            {"error": "Check the submitted fields.", "fields": list(form.errors)},
            status=400,
        )
    submission = form.save()
    return JsonResponse({"ok": True, "id": submission.id}, status=201)


class PreregisterView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = PreregisterSerializer

    def create(self, request, *args, **kwargs):
        super().create(request, *args, **kwargs)
        return Response({"detail": "Verification email sent."}, status=201)


class CompleteRegistrationView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = FinishRegistrationSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        # Manually set email as verified
        email_address = EmailAddress.objects.get(user=user, email=user.email)
        email_address.verified = True
        email_address.save()
        return Response({"detail": "Registration complete. Please log in."}, status=200)

class LoginView(RestAuthLoginView):
    """Exposed under /users/login/ – CSRF-exempt, JSON only."""
    pass
