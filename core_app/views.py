import requests
from django.contrib.auth import get_user_model
from django.shortcuts import redirect

User = get_user_model()

def yandex_login(request):
    return redirect(
        f"https://lara2-dev.app.lizaalert.ru/oauth?"
        f"&client_secret=LoOHRCodTO4d7NzeyXWT0Ai08wORSwCuQh1gE68gDilpFNYateHEzQsVEPHHATjRr3tUmmsovQnPJk3vzXuZXbXQk8PuOHSw8jCU"
        f"&redirect_uri=/yandex-token"
    )

def yandex_callback(request):
    code = request.GET.get("code")
    print(code)
    if not code:
        return redirect("/admin/login/")
    headers = {
        'Authorization': f'Bearer LoOHRCodTO4d7NzeyXWT0Ai08wORSwCuQh1gE68gDilpFNYateHEzQsVEPHHATjRr3tUmmsovQnPJk3vzXuZXbXQk8PuOHSw8jCU',
        'Accept': 'application/json' # Often useful to specify you expect JSON
    }
    response = requests.post(
        f"https://lara2-dev.app.lizaalert.ru/api/integration/partner/oauth/{code}",
        headers=headers
    )
    print(response)
    print(response.json())
    return redirect("/admin/")
