from django.shortcuts import render
from django.http import HttpResponse
from pdf_file.models import course1

# Display Course List
def courselist2(request):
    courses = course1.objects.all()
    return render(request, 'course_list.html', {'course_list1': courses})


# CSV Generation
import csv

def generateCSV(request):
    courses = course1.objects.all()

    resp = HttpResponse(content_type='text/csv')
    resp['Content-Disposition'] = 'attachment; filename=course_data.csv'

    writer = csv.writer(resp)

    writer.writerow(['Course Code', 'Course Name', 'Course Credits'])

    for c in courses:
        writer.writerow([c.coursecode, c.coursename, c.credits])

    return resp


# PDF Generation
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table

def generatePDF(request):

    courses = course1.objects.all()

    resp = HttpResponse(content_type='application/pdf')

    resp['Content-Disposition'] = 'attachment; filename=course_data.pdf'

    pdf = SimpleDocTemplate(resp, pagesize=A4)

    table_data = [['Course Code', 'Course Name', 'Course Credits']]

    for c in courses:
        table_data.append([c.coursecode, c.coursename, c.credits])

    table = Table(table_data)

    pdf.build([table])

    return resp