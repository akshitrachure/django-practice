

class TestLocationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/testing_middleware'):
            if request.method == 'POST':
                if request.POST.get('location') == "IN":
                    from django.http import HttpResponseForbidden
                    return HttpResponseForbidden("Access Denied: Sorry, Your are not allowed.")        
        
                response = self.get_response(request)
               
                decoded = response.content.decode('utf-8')
                modified = decoded + " Request is processed and we did " + ("something." if decoded != "" else "nothing.")
                response.content = modified.encode('utf-8')
                return response
        
        response = self.get_response(request)
        return response