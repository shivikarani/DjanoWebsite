from django.http import HttpResponse ,HttpResponseRedirect
from django.shortcuts import render,redirect
from .forms import usersform
# def home(request):
#     data={
#         'title':'home',
#         'b':['welcome shivika to my website','jjjjjj','shikha','suman'],
#         'numbers':[],

#         'dic':[

#             {'name':'shivika','phone':75057880347},
#             {'name':'shiv','phone':7497840904}
#         ]
#     }
    
#     return render(request,"index.html",data)
def home(request):
    if request.method=="GET":
        output=request.GET['output']
    return render(request,"index.html",{'output':output})
def courseDetails(request,courseid):
    return HttpResponse(courseid)
def course(request):
    return HttpResponse("hiii hlio")
def form(request):
    dat=''
    try:
        # var1=request.GET['name']
        # var2=request.GET['pass']
        var1=request.GET.get('name')
        var2=request.GET.get('pass')
        print(var1,var2)
        dat=f'name={var1} and password={var2} '
    except:
       pass

    return render(request,'form.html',{'outputt':dat})
def submitForm(request):
    return HttpResponse(request)
def formwithpostmethod(request):
    finale=0
    fn=usersform()
    data={'form':fn}
    try:
        if request.method=="POST":
        # var1=request.POST['name']
        # var2=request.POST['pass']
            var1=int(request.POST.get('name'))
            var2=int(request.POST.get('pass'))
            print(var1,var2)
            finale=var1+var2
            data={
                'n1':var1,
                'n2':var2,
                'form':fn,
                'output':finale
            }
            url='/?output={}'.format(finale)
            # return HttpResponseRedirect('/')
            return redirect(url)
    except:
        pass

    return render(request,'formwithpostmethod.html',data)
