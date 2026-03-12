from django.shortcuts import render, redirect
from .firebase import db

def student_dashboard(request):
    if request.method == "POST":
        # Task 3: Capture data from the dynamic form
        name = request.POST.get("name")
        score = int(request.POST.get("score"))
        subject = request.POST.get("subject") # Task 1
        exam_date = request.POST.get("exam_date") # Task 1
        
        # Add to Firebase Collection
        db.collection("students").add({
            "name": name,
            "score": score,
            "subject": subject,
            "exam_date": exam_date
        })
        return redirect('home')

    # Retrieve data for the chart
    docs = db.collection("students").stream()
    labels = []
    scores = []
    
    for doc in docs:
        item = doc.to_dict()
        # Task 1: Use Name and Subject for the chart labels
        labels.append(f"{item.get('name')} - {item.get('subject')}")
        scores.append(item.get("score"))

    return render(request, "dashboard.html", {"labels": labels, "scores": scores})