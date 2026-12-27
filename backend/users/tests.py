from django.test import TestCase
from django.urls import reverse

from .models import JoinSubmission


class JoinSubmissionTests(TestCase):
    def setUp(self):
        self.url = reverse("join-submit")
        self.example = {
            "fullName": "Demo Applicant",
            "email": "demo@example.invalid",
            "phone": "0000000000",
            "course": "Demo course",
            "qualification": "Demo qualification",
            "skills": "Python",
        }

    def submit(self, data):
        return self.client.post(self.url, data, content_type="application/json")

    def test_valid_submission(self):
        response = self.submit(self.example)
        self.assertEqual(response.status_code, 201)
        self.assertTrue(response.json()["ok"])
        row = JoinSubmission.objects.get(pk=response.json()["id"])
        self.assertEqual(row.full_name, "Demo Applicant")
        self.assertEqual(row.course, "Demo course")

    def test_invalid_email_does_not_save(self):
        response = self.submit({**self.example, "email": "not-an-email"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("email", response.json()["fields"])
        self.assertFalse(JoinSubmission.objects.exists())

    def test_required_fields_do_not_save(self):
        response = self.submit({"fullName": "Demo"})
        self.assertEqual(response.status_code, 400)
        self.assertFalse(JoinSubmission.objects.exists())

    def test_malformed_json_does_not_save(self):
        response = self.client.post(self.url, "{ broken", content_type="application/json")
        self.assertEqual(response.status_code, 400)
        self.assertFalse(JoinSubmission.objects.exists())

    def test_invalid_shape_does_not_save(self):
        self.assertEqual(self.submit({**self.example, "skills": ["Python"]}).status_code, 400)
        self.assertEqual(self.submit("[]").status_code, 400)
        self.assertFalse(JoinSubmission.objects.exists())

    def test_method_and_content_type(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.assertEqual(self.client.post(self.url, self.example).status_code, 415)
        self.assertFalse(JoinSubmission.objects.exists())
