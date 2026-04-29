from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import StudyPlan
import os

def generate_mock_plan(subject, level, duration):
    """
    Mock AI function to generate a study plan.
    You can replace this with actual OpenAI API calls.
    """
    plan = f"Study Plan for {subject} ({level}) - {duration} Days\n\n"
    for day in range(1, duration + 1):
        plan += f"**Day {day}:**\n"
        plan += f"- Introduction to {subject} Day {day} concepts.\n"
        plan += f"- Practice {level.lower()}-level exercises.\n"
        if day % 3 == 0:
            plan += f"- Review and quiz for days {day-2} to {day}.\n"
        plan += "\n"
    return plan

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'planner/signup.html', {'form': form})

@login_required
def home(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        level = request.POST.get('level')
        duration = int(request.POST.get('duration'))
        
        # Generate plan text
        # If you have an OpenAI API key, you can integrate it here:
        # import openai
        # openai.api_key = os.getenv("OPENAI_API_KEY")
        # response = openai.ChatCompletion.create(...)
        # generated_text = response.choices[0].message['content']
        
        generated_text = generate_mock_plan(subject, level, duration)
        
        # Save to database
        plan = StudyPlan.objects.create(
            user=request.user,
            subject=subject,
            level=level,
            duration=duration,
            generated_text=generated_text
        )
        return redirect('result', plan_id=plan.id)
        
    return render(request, 'planner/home.html', {'levels': StudyPlan.LEVEL_CHOICES})

@login_required
def result(request, plan_id):
    plan = get_object_or_404(StudyPlan, id=plan_id, user=request.user)
    return render(request, 'planner/result.html', {'plan': plan})

@login_required
def history(request):
    plans = StudyPlan.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'planner/history.html', {'plans': plans})
