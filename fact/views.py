from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.cache import cache
from datetime import datetime
import sys

def factorial(n):
    r=1
    for i in range(2,n+1):
        r*=i
    return r

@api_view(['GET'])
def factorial_view(request,n):
    if n<1 or n>20000:
        return Response({'error':'n must be between 1 and 20000'},status=400)
    
    key='fact_'+str(n)
    result=cache.get(key)
    
    if result:
        return Response({'Number':n,'Factorial':result,'Digits':len(result),'computed_at':datetime.utcnow().isoformat()+'Z','Cached':True})
    
    num=factorial(n)
    old_limit=sys.get_int_max_str_digits()
    sys.set_int_max_str_digits(0)
    fact=str(num)
    sys.set_int_max_str_digits(old_limit)
    cache.set(key,fact,3600)
    
    return Response({'Number':n,'Factorial':fact,'Digits':len(fact),'computed_at':datetime.utcnow().isoformat()+'Z','Cached':False})
    
    return Response({'Number':n,'Factorial':fact,'Digits':len(fact),'computed_at':datetime.utcnow().isoformat()+'Z','Cached':False})

