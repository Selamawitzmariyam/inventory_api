from django.http import HttpResponse
def home(request):
    return HttpResponse("inventory api is working ")



