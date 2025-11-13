from django.shortcuts import render

# Create your views here.

def diagnosis_view(request):
    return render(request, 'diagnosis/diagnosis.html')

def analysis_view(request):
    return render(request, 'diagnosis/analysis.html')

def guidelines_view(request):
    return render(request, 'diagnosis/guidelines.html')