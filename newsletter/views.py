from django.conf import settings
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt

from . import forms


@csrf_exempt
def index(request):
    """
    Index view for newsletter app
    """
    form = forms.SubscriptionForm(data=request.POST or None)

    success_url = getattr(settings, "NEWSLETTER_SUCCESS_URL", "newsletter:index")
    http_referer = getattr(settings, "NEWSLETTER_HTTP_REFERER", False)

    template_name = "newsletter/index.html"

    if form.is_valid():
        form.save()
        if http_referer:
            success_url = request.META.get("HTTP_REFERER")
        return redirect(reverse(success_url) + "?thanks")

    return render(
        request,
        template_name,
        {"form": form, "thanks": "thanks" in request.GET},
    )
