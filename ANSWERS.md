# Views and URLs

## 1. Why save the photo before calling `classify_image()`?

Saving the photo gives it a path on disk. The classifier uses `prediction.image.path` to open the image.

## 2. Why redirect after a POST?

The redirect makes the browser load the result page with a GET request. Refreshing that page won’t submit the photo again or create a duplicate prediction.

## 3. What happens if `Prediction.objects.get(pk=pk)` can’t find the prediction?

It raises `Prediction.DoesNotExist`. If the view doesn’t catch that exception, the user gets a 500 server error instead of a 404 page.

## 4. Why doesn’t `upload_view` import TensorFlow?

The view calls `classify_image()`, which handles TensorFlow. Keeping that logic in the classifier makes the code easier to organize and debug.

## 5. How did the contract table help me check the AI-generated templates?

The AI could have used `confidence` and displayed 0.85% for a score of 0.85. I checked the template against the contract table and confirmed it uses `confidence_percent` to display 85%.
