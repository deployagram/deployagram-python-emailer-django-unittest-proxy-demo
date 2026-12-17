from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from emailer.email import Email, MalformedEmailError, parse_email


@csrf_exempt
@require_POST
def receive_email(request) -> HttpResponse:
    try:
        email = parse_email(request.body.decode("utf-8"))
    except (MalformedEmailError, UnicodeDecodeError):
        return HttpResponse(status=400, content_type="application/json")
    log_receipt(email)
    return HttpResponse(status=204, content_type="application/json")


def log_receipt(email: Email) -> None:
    print(f'Received email for {email.email} with subject "{email.subject}": {email.body}')
