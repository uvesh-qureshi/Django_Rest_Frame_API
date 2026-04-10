from django.http import HttpResponse,JsonResponse

def home_page(request):
    print("hello sir")
    
    friend=[
        'ankit',
        'tarun',
        'akansha',
        'aadita'
    ]
    
    
    return JsonResponse (friend,safe=False)
    return HttpResponse("hello sir can i you help you")
    