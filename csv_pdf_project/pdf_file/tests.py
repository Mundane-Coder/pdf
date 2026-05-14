from django.test import TestCase

from .models import course1


class CourseExportTests(TestCase):
    def setUp(self):
        course1.objects.create(
            coursecode="BIS601",
            coursename="Full Stack Development",
            credits=4,
        )

    def test_course_list_page_loads(self):
        response = self.client.get("/courses/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "BIS601")
        self.assertContains(response, "Full Stack Development")

    def test_csv_export_loads(self):
        response = self.client.get("/courses/generateCSV/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/csv")
        self.assertIn("course_data.csv", response["Content-Disposition"])
        self.assertContains(response, "BIS601")

    def test_pdf_export_loads(self):
        response = self.client.get("/courses/generatePDF/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertIn("course_data.pdf", response["Content-Disposition"])
        self.assertTrue(response.content.startswith(b"%PDF"))
