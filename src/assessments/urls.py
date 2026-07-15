from django.urls import path

from .views import (
    assessment_question,
    assessment_result,
    start_assessment,
)


app_name = "assessments"

urlpatterns = [
    path(
        "iniciar/",
        start_assessment,
        name="start",
    ),
    path(
        "<int:assessment_id>/pregunta/",
        assessment_question,
        name="question",
    ),
    path(
        "<int:assessment_id>/resultado/",
        assessment_result,
        name="result",
    ),
]