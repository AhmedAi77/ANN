from django.shortcuts import render, get_object_or_404
from ..models.prediction import Prediction


def result_view(request, pk):
    prediction = get_object_or_404(Prediction, pk=pk)
    history = Prediction.objects.order_by("-created_at")[:10]

    context = {
        "prediction": prediction,
        "history": history,
    }

    return render(request, "object_detection/result.html", context)