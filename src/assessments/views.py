from django.db.models import Case, IntegerField, Value, When
from django.shortcuts import get_object_or_404, redirect, render

from organizations.models import Organization

from .models import Answer, Assessment, Question


def start_assessment(request):
    """
    Permite seleccionar una organización y crear un nuevo diagnóstico.
    """

    organizations = Organization.objects.filter(is_active=True)

    if request.method == "POST":
        organization_id = request.POST.get("organization")

        organization = get_object_or_404(
            Organization,
            pk=organization_id,
            is_active=True,
        )

        assessment = Assessment.objects.create(
            organization=organization,
            status="in_progress",
            created_by=request.user if request.user.is_authenticated else None,
        )

        return redirect(
            "assessments:question",
            assessment_id=assessment.id,
        )

    return render(
        request,
        "assessments/start.html",
        {
            "organizations": organizations,
        },
    )


def get_ordered_questions():
    """
    Devuelve las preguntas en el orden lógico del diagnóstico.
    """

    section_order = Case(
        When(section="context", then=Value(1)),
        When(section="assets", then=Value(2)),
        When(section="access", then=Value(3)),
        When(section="backup", then=Value(4)),
        When(section="people", then=Value(5)),
        When(section="incidents", then=Value(6)),
        When(section="continuity", then=Value(7)),
        default=Value(99),
        output_field=IntegerField(),
    )

    return (
        Question.objects
        .filter(is_active=True)
        .annotate(section_position=section_order)
        .order_by("section_position", "order", "id")
    )


def assessment_question(request, assessment_id):
    """
    Muestra, guarda y avanza por las preguntas del diagnóstico.
    """

    assessment = get_object_or_404(
        Assessment,
        pk=assessment_id,
    )

    questions = list(get_ordered_questions())

    answered_ids = set(
        assessment.answers.values_list(
            "question_id",
            flat=True,
        )
    )

    question = next(
        (
            item
            for item in questions
            if item.id not in answered_ids
        ),
        None,
    )

    if question is None:
        assessment.status = "completed"
        assessment.save(
            update_fields=["status", "updated_at"],
        )

        return redirect(
            "assessments:result",
            assessment_id=assessment.id,
        )

    if request.method == "POST":
        value = request.POST.get("value")
        comment = request.POST.get("comment", "").strip()

        valid_values = {
            "yes",
            "partial",
            "no",
            "unknown",
        }

        if value not in valid_values:
            return render(
                request,
                "assessments/question.html",
                {
                    "assessment": assessment,
                    "question": question,
                    "answered_count": len(answered_ids),
                    "total_questions": len(questions),
                    "error": "Seleccione una respuesta válida.",
                },
            )

        Answer.objects.update_or_create(
            assessment=assessment,
            question=question,
            defaults={
                "value": value,
                "comment": comment,
                "answered_by": (
                    request.user
                    if request.user.is_authenticated
                    else None
                ),
            },
        )

        return redirect(
            "assessments:question",
            assessment_id=assessment.id,
        )

    return render(
        request,
        "assessments/question.html",
        {
            "assessment": assessment,
            "question": question,
            "answered_count": len(answered_ids),
            "total_questions": len(questions),
        },
    )


def assessment_result(request, assessment_id):
    """
    Presenta el resultado preliminar del diagnóstico.
    """

    assessment = get_object_or_404(
        Assessment,
        pk=assessment_id,
    )

    answers = assessment.answers.select_related("question")

    score_values = {
        "yes": 1,
        "partial": 0.5,
        "no": 0,
        "unknown": 0,
    }

    maximum_score = sum(
        answer.question.weight
        for answer in answers
    )

    obtained_score = sum(
        score_values.get(answer.value, 0)
        * answer.question.weight
        for answer in answers
    )

    maturity_percentage = (
        round(
            (obtained_score / maximum_score) * 100,
            1,
        )
        if maximum_score
        else 0
    )

    if maturity_percentage >= 80:
        maturity_level = "Alto"
    elif maturity_percentage >= 60:
        maturity_level = "Medio"
    elif maturity_percentage >= 40:
        maturity_level = "Básico"
    else:
        maturity_level = "Inicial"

    return render(
        request,
        "assessments/result.html",
        {
            "assessment": assessment,
            "answers": answers,
            "maturity_percentage": maturity_percentage,
            "maturity_level": maturity_level,
        },
    )