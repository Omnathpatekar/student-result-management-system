from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Sum
from django.contrib import messages
from .models import Student, Subject, Result
from .forms import StudentForm, SubjectForm, ResultForm


def home(request):
    return render(request, 'home.html')


# ---------- STUDENTS ----------

def student_list(request):
    query = request.GET.get('q', '')
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(student_id__icontains=query) | Q(full_name__icontains=query)
        )
    return render(request, 'students/student_list.html', {'students': students, 'query': query})


def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add Student'})


def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    results = student.results.all()
    return render(request, 'students/student_detail.html', {'student': student, 'results': results})


# ---------- SUBJECTS ----------

def subject_list(request):
    subjects = Subject.objects.all()
    return render(request, 'subjects/subject_list.html', {'subjects': subjects})


def subject_add(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject added successfully.')
            return redirect('subject_list')
    else:
        form = SubjectForm()
    return render(request, 'subjects/subject_form.html', {'form': form, 'title': 'Add Subject'})


def subject_edit(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        form = SubjectForm(request.POST, instance=subject)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject updated successfully.')
            return redirect('subject_list')
    else:
        form = SubjectForm(instance=subject)
    return render(request, 'subjects/subject_form.html', {'form': form, 'title': 'Edit Subject'})


def subject_delete(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        subject.delete()
        messages.success(request, 'Subject deleted successfully.')
        return redirect('subject_list')
    return render(request, 'subjects/subject_confirm_delete.html', {'subject': subject})


# ---------- RESULTS ----------

def result_list(request):
    results = Result.objects.select_related('student', 'subject').all()
    return render(request, 'results/result_list.html', {'results': results})


def result_add(request):
    if request.method == 'POST':
        form = ResultForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Result added successfully.')
                return redirect('result_list')
            except Exception:
                messages.error(request, 'This result already exists for this student, subject and semester.')
    else:
        form = ResultForm()
    return render(request, 'results/result_form.html', {'form': form, 'title': 'Add Result'})


def result_delete(request, pk):
    result = get_object_or_404(Result, pk=pk)
    if request.method == 'POST':
        result.delete()
        messages.success(request, 'Result deleted successfully.')
        return redirect('result_list')
    return render(request, 'results/result_confirm_delete.html', {'result': result})


def search_result(request):
    student = None
    results = []
    total_marks = 0
    max_marks = 0
    percentage = 0
    status = None

    student_id = request.GET.get('student_id')
    if student_id:
        student = Student.objects.filter(student_id=student_id).first()
        if student:
            results = student.results.select_related('subject').all()
            total_marks = sum(r.marks_obtained for r in results)
            max_marks = sum(r.subject.max_marks for r in results)
            if max_marks > 0:
                percentage = round((total_marks / max_marks) * 100, 2)
                status = 'PASS' if percentage >= 40 else 'FAIL'
        else:
            messages.error(request, 'No student found with that Student ID.')

    context = {
        'student': student,
        'results': results,
        'total_marks': total_marks,
        'max_marks': max_marks,
        'percentage': percentage,
        'status': status,
    }
    return render(request, 'results/search_result.html', context)


# ---------- DASHBOARD ----------

def dashboard(request):
    total_students = Student.objects.count()
    total_subjects = Subject.objects.count()
    total_results = Result.objects.count()

    passed = 0
    failed = 0
    for student in Student.objects.all():
        results = student.results.select_related('subject').all()
        if results.exists():
            total = sum(r.marks_obtained for r in results)
            max_total = sum(r.subject.max_marks for r in results)
            if max_total > 0:
                percentage = (total / max_total) * 100
                if percentage >= 40:
                    passed += 1
                else:
                    failed += 1

    context = {
        'total_students': total_students,
        'total_subjects': total_subjects,
        'total_results': total_results,
        'passed': passed,
        'failed': failed,
    }
    return render(request, 'dashboard.html', context)