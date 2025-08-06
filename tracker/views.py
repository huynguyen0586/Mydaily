from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import TaskForm, JournalForm
from .models import Task, JournalEntry
from datetime import datetime
import calendar
from django.utils import timezone

# Homepage view: requires user login
@login_required
def home(request):
    # Fetch tasks and journal entries for logged-in user, ordered by creation date
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    journal_entries = JournalEntry.objects.filter(user=request.user).order_by('-date')

    if request.method == 'POST':
        # Handle adding a new task
        if 'add_task' in request.POST:
            task_form = TaskForm(request.POST)
            if task_form.is_valid():
                task = task_form.save(commit=False)
                task.user = request.user  # Assign current user
                task.save()
                return redirect('home')

        # Handle adding a new journal entry
        elif 'add_journal' in request.POST:
            journal_form = JournalForm(request.POST)
            if journal_form.is_valid():
                journal = journal_form.save(commit=False)
                journal.user = request.user  # Assign current user
                journal.save()
                return redirect('home')

        # Toggle task completion status
        elif 'toggle_task_id' in request.POST:
            task_id = request.POST.get('toggle_task_id')
            task = Task.objects.get(id=task_id, user=request.user)
            task.completed = not task.completed
            task.save()
            return redirect('home')

        # Delete a task by ID
        elif 'delete_task_id' in request.POST:
            task_id = request.POST.get('delete_task_id')
            Task.objects.filter(id=task_id, user=request.user).delete()
            return redirect('home')

        # Delete a journal entry by ID
        elif 'delete_journal_id' in request.POST:
            journal_id = request.POST.get('delete_journal_id')
            JournalEntry.objects.filter(id=journal_id, user=request.user).delete()
            return redirect('home')

        # Edit an existing task
        elif 'edit_task_id' in request.POST:
            task_id = request.POST.get('edit_task_id')
            task = Task.objects.get(id=task_id, user=request.user)
            form = TaskForm(request.POST, instance=task)
            if form.is_valid():
                form.save()
                return redirect('home')

        # Edit an existing journal entry
        elif 'edit_journal_id' in request.POST:
            journal_id = request.POST.get('edit_journal_id')
            entry = JournalEntry.objects.get(id=journal_id, user=request.user)
            form = JournalForm(request.POST, instance=entry)
            if form.is_valid():
                form.save()
                return redirect('home')
    else:
        # Initialize empty forms for GET requests
        task_form = TaskForm()
        journal_form = JournalForm()

    context = {
        'task_form': task_form,
        'journal_form': journal_form,
        'tasks': tasks,
        'journal_entries': journal_entries,
    }
    return render(request, 'tracker/home.html', context)


# User registration/signup view
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()  # Save new user
            login(request, user)  # Log in newly created user
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'tracker/signup.html', {'form': form})


# User login view
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)  # Log user in
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'tracker/login.html', {'form': form})


# User logout view
def logout_view(request):
    logout(request)  # Log out user
    return redirect('login')


# Calendar view showing monthly calendar and entries for selected date
@login_required
def calendar_view(request, year=None, month=None):
    today = timezone.now().date()
    year = year or today.year  # Use current year if none provided
    month = month or today.month  # Use current month if none provided

    cal = calendar.Calendar()
    month_days = cal.monthdayscalendar(year, month)  # Get weeks with days for the month
    month_name = calendar.month_name[month]  # Get month's full name

    selected_date = request.GET.get("date")  # Get date from query parameter
    tasks = []
    journal_entries = []

    if selected_date:
        try:
            selected_date_obj = datetime.strptime(selected_date, "%Y-%m-%d").date()

            # Filter tasks created on the selected date
            tasks = Task.objects.filter(user=request.user, created_at__date=selected_date_obj)
            # Filter journal entries with exact selected date
            journal_entries = JournalEntry.objects.filter(user=request.user, date=selected_date_obj)
        except ValueError:
            selected_date_obj = None
    else:
        selected_date_obj = None

    # Calculate previous and next month/year for navigation
    if month == 1:
        prev_month = 12
        prev_year = year - 1
    else:
        prev_month = month - 1
        prev_year = year

    if month == 12:   
        next_month = 1
        next_year = year + 1
    else:
        next_month = month + 1
        next_year = year

    context = {
        'year': year,
        'month': month,
        'month_name': month_name,
        'month_days': month_days,
        'selected_date': selected_date_obj,
        'tasks': tasks,
        'journal_entries': journal_entries,
        'prev_month': prev_month,
        'prev_year': prev_year,
        'next_month': next_month,
        'next_year': next_year,
    }
    return render(request, 'tracker/calendar.html', context)
