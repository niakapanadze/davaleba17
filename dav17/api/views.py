from decimal import Decimal
from django.db.models import Q, F
from django.shortcuts import render
from .models import Movie


def movies_tasks_view(request):
    q1_cheapest_order = Movie.objects.order_by("price")

    q2_top5_cheapest = Movie.objects.order_by("price")[:5]

    q3_high_rating_over_2h = Movie.objects.filter(rating__gte=8.0, duration__gt=120)

    q4_title_and_director = Movie.objects.values("title", "director")

    q5_price_20_to_80 = Movie.objects.filter(price__gte=Decimal("20.00"), price__lte=Decimal("80.00"))

    q6_starts_s_or_the = Movie.objects.filter(Q(title__istartswith="S") | Q(title__istartswith="The"))

    q7_over_150m_or_under_30gel = Movie.objects.filter(Q(duration__gt=150) | Q(price__lt=Decimal("30.00")))

    q8_scifi_high_or_nolan = Movie.objects.filter((Q(genre__iexact="Sci-Fi") & Q(rating__gt=8.0)) | Q(director__iexact="Christopher Nolan"))

    q9_rating_gt_price = Movie.objects.filter(rating__gt=F("price"))

    context = {
        "q1_cheapest_order": q1_cheapest_order,
        "q2_top5_cheapest": q2_top5_cheapest,
        "q3_high_rating_over_2h": q3_high_rating_over_2h,
        "q4_title_and_director": q4_title_and_director,
        "q5_price_20_to_80": q5_price_20_to_80,
        "q6_starts_s_or_the": q6_starts_s_or_the,
        "q7_over_150m_or_under_30gel": q7_over_150m_or_under_30gel,
        "q8_scifi_high_or_nolan": q8_scifi_high_or_nolan,
        "q9_rating_gt_price": q9_rating_gt_price,
    }
    return render(request, "tasks.html", context)