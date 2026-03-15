from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import re


def home(request):
    return render(request, 'home.html')


@csrf_exempt
def auto_reply_email(request):
    if request.method == 'POST':
        body = json.loads(request.body)
        paragraph = body.get('content', '')

        # Extract sender name from the end (e.g., "Regards, Bryan.")
        match = re.search(r'(?:Regards|Thanks|Sincerely|Best|Cheers),\s*([A-Za-z]+)', paragraph)
        sender_name = match.group(1) if match else 'there'

        # Extract recipient name from the beginning (e.g., "Hi Foo,")
        recipient_match = re.search(r'^(?:Hi|Hello|Dear)\s+([A-Za-z]+)', paragraph)
        recipient_name = recipient_match.group(1) if recipient_match else 'Me'

        reply = f"Hi {sender_name}, thanks for your email. I will get back to you soon. Best, {recipient_name}."
        return JsonResponse({'reply': reply})

    return JsonResponse({'error': 'Invalid request'}, status=400)