from django.shortcuts import render, redirect

from ..models.prediction import Prediction
from ..ml.classifier import classify_image


def upload_view(request):
    if request.method == 'POST' and request.FILES.get('image'):

        # 1. Save the uploaded image
        prediction = Prediction.objects.create(
            image=request.FILES.get('image')
        )

        # 2. Send the saved image to the neural network
        label, confidence = classify_image(prediction.image.path)

        # 3. Update the database with the result
        prediction.label = label
        prediction.confidence = confidence
        prediction.save()

        # 4. Redirect to the result page
        return redirect('result', pk=prediction.pk)

    # 5. Show the upload form
    return render(request, 'object_detection/upload.html')