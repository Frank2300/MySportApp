from django.shortcuts import render
from .models import HeartData  # Import your model


def get_recommendation(request):
    context = {}
    if request.method == "POST":
        baseline = float(request.POST.get('baseline'))
        hrv = float(request.POST.get('hrv'))

        # Calculate Logic
        ratio = hrv / baseline
        if ratio > 1.1:
            res = "Excellent Recovery: Go Hard!"
        elif ratio >= 0.9:
            res = "Normal: Standard Training."
        else:
            res = "Fatigued: Rest Day."

        # --- NEW: Save to SQLite ---
        HeartData.objects.create(
            hrv_baseline=baseline,
            current_hrv=hrv,
            recommendation=res
        )

        # Fetch history to show on the page
        context['history'] = HeartData.objects.all().order_by('-date')[:5]
        context['result'] = res

    return render(request, 'recommendation.html', context)