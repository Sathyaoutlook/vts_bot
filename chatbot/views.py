from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
import json
import openpyxl
import csv
from .models import Course, Communication
from .intent_engine import ResponseGenerator, IntentDetector


def chatbot_view(request):
    """Main chatbot interface"""
    courses = Course.objects.all()
    return render(request, 'chatbot/chatbot.html', {'courses': courses})


@require_http_methods(["POST"])
@csrf_exempt
def chat_api(request):
    """API endpoint for chat messages"""
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
        last_course = data.get('last_course', None)
        
        if not user_message:
            return JsonResponse({'error': 'Empty message'}, status=400)
        
        # Check for special commands
        if user_message.lower() in ['list courses', 'show courses', 'available courses']:
            bot_response = ResponseGenerator.list_all_courses()
        else:
            bot_response = ResponseGenerator.generate_response(user_message, last_course)
        
        return JsonResponse({
            'user_message': user_message,
            'bot_response': bot_response
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def admin_login(request):
    """Admin login page"""
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            return render(request, 'chatbot/admin_login.html', {'error': 'Invalid credentials or not an admin'})
    
    return render(request, 'chatbot/admin_login.html')


def admin_logout(request):
    """Admin logout"""
    logout(request)
    return redirect('admin_login')


@login_required(login_url='admin_login')
def admin_dashboard(request):
    """Admin dashboard"""
    if not request.user.is_staff:
        return redirect('admin_login')
    
    courses = Course.objects.all()
    return render(request, 'chatbot/admin_dashboard.html', {'courses': courses})


@login_required(login_url='admin_login')
def add_course(request):
    """Add new course"""
    if not request.user.is_staff:
        return redirect('admin_login')
    
    if request.method == 'POST':
        try:
            course = Course(
                name=request.POST.get('name'),
                description=request.POST.get('description'),
                duration=request.POST.get('duration'),
                fees=request.POST.get('fees'),
                syllabus=request.POST.get('syllabus'),
                timing=request.POST.get('timing'),
                instructor=request.POST.get('instructor', ''),
                prerequisites=request.POST.get('prerequisites', '')
            )
            course.save()
            return redirect('admin_dashboard')
        except Exception as e:
            return render(request, 'chatbot/add_course.html', {'error': str(e)})
    
    return render(request, 'chatbot/add_course.html')


@login_required(login_url='admin_login')
def edit_course(request, course_id):
    """Edit existing course"""
    if not request.user.is_staff:
        return redirect('admin_login')
    
    course = get_object_or_404(Course, id=course_id)
    
    if request.method == 'POST':
        try:
            course.name = request.POST.get('name')
            course.description = request.POST.get('description')
            course.duration = request.POST.get('duration')
            course.fees = request.POST.get('fees')
            course.syllabus = request.POST.get('syllabus')
            course.timing = request.POST.get('timing')
            course.instructor = request.POST.get('instructor', '')
            course.prerequisites = request.POST.get('prerequisites', '')
            course.save()
            return redirect('admin_dashboard')
        except Exception as e:
            return render(request, 'chatbot/edit_course.html', {'course': course, 'error': str(e)})
    
    return render(request, 'chatbot/edit_course.html', {'course': course})


@login_required(login_url='admin_login')
def delete_course(request, course_id):
    """Delete course"""
    if not request.user.is_staff:
        return redirect('admin_login')
    
    course = get_object_or_404(Course, id=course_id)
    course.delete()
    return redirect('admin_dashboard')


@login_required(login_url='admin_login')
def import_courses(request):
    """Import courses from Excel"""
    if not request.user.is_staff:
        return redirect('admin_login')
    
    if request.method == 'POST':
        try:
            excel_file = request.FILES.get('excel_file')
            if not excel_file:
                return render(request, 'chatbot/import_courses.html', {'error': 'No file uploaded'})
            
            workbook = openpyxl.load_workbook(excel_file)
            worksheet = workbook.active
            
            imported_count = 0
            errors = []
            
            for row_idx, row in enumerate(worksheet.iter_rows(min_row=2, values_only=True), start=2):
                try:
                    if not row[0]:
                        continue
                    
                    course, created = Course.objects.get_or_create(
                        name=row[0],
                        defaults={
                            'description': row[1] or '',
                            'duration': row[2] or '',
                            'fees': row[3] or '',
                            'syllabus': row[4] or '',
                            'timing': row[5] or '',
                            'instructor': row[6] or '',
                            'prerequisites': row[7] or ''
                        }
                    )
                    if created:
                        imported_count += 1
                except Exception as e:
                    errors.append(f"Row {row_idx}: {str(e)}")
            
            message = f"Successfully imported {imported_count} courses."
            if errors:
                message += f" Errors: {', '.join(errors[:5])}"
            
            return render(request, 'chatbot/import_courses.html', {'success': message})
        except Exception as e:
            return render(request, 'chatbot/import_courses.html', {'error': f'Import failed: {str(e)}'})
    
    return render(request, 'chatbot/import_courses.html')


@login_required(login_url='admin_login')
def import_communications(request):
    """Import communications from CSV/Excel"""
    if not request.user.is_staff:
        return redirect('admin_login')
    
    if request.method == 'POST':
        try:
            file = request.FILES.get('file')
            if not file:
                return render(request, 'chatbot/import_communications.html', {'error': 'No file uploaded'})
            
            imported_count = 0
            errors = []
            
            # Handle CSV files
            if file.name.endswith('.csv'):
                file.seek(0)
                reader = csv.reader(file.read().decode('utf-8').splitlines())
                for row_idx, row in enumerate(reader, start=1):
                    if row_idx == 1:  # Skip header
                        continue
                    try:
                        if len(row) < 2:
                            continue
                        
                        trigger_keyword = row[0].strip()
                        message = row[1].strip()
                        message_type = row[2].strip() if len(row) > 2 else 'custom'
                        
                        comm, created = Communication.objects.get_or_create(
                            trigger_keyword=trigger_keyword,
                            defaults={
                                'message': message,
                                'message_type': message_type,
                                'is_active': True
                            }
                        )
                        if created:
                            imported_count += 1
                    except Exception as e:
                        errors.append(f"Row {row_idx}: {str(e)}")
            
            # Handle Excel files
            elif file.name.endswith(('.xlsx', '.xls')):
                workbook = openpyxl.load_workbook(file)
                worksheet = workbook.active
                
                for row_idx, row in enumerate(worksheet.iter_rows(min_row=2, values_only=True), start=2):
                    try:
                        if not row[0]:
                            continue
                        
                        trigger_keyword = str(row[0]).strip()
                        message = str(row[1]).strip() if row[1] else ''
                        message_type = str(row[2]).strip() if len(row) > 2 and row[2] else 'custom'
                        
                        comm, created = Communication.objects.get_or_create(
                            trigger_keyword=trigger_keyword,
                            defaults={
                                'message': message,
                                'message_type': message_type,
                                'is_active': True
                            }
                        )
                        if created:
                            imported_count += 1
                    except Exception as e:
                        errors.append(f"Row {row_idx}: {str(e)}")
            
            message = f"Successfully imported {imported_count} communications."
            if errors:
                message += f" Errors: {', '.join(errors[:5])}"
            
            return render(request, 'chatbot/import_communications.html', {'success': message})
        except Exception as e:
            return render(request, 'chatbot/import_communications.html', {'error': f'Import failed: {str(e)}'})
    
    return render(request, 'chatbot/import_communications.html')
