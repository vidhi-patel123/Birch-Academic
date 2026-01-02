from django.shortcuts import render, redirect
from .models import *
from django.http import HttpResponse
from django.conf import settings
from django.core.mail import send_mail
import random
from django.contrib import messages
#-----------FORGOT-PASSWORD--------
from django.contrib.auth.hashers import check_password,make_password
# ------------Redem--------------
from django.utils import timezone
from django.contrib.auth.decorators import login_required
import logging
logger = logging.getLogger(__name__)
import string
# -----------A to Z----------------
from django.core.paginator import Paginator
#----------BOOK-DOWNLOAD------------
from django.http import FileResponse, Http404
# ------------JOURNALS-------------
from django.http import FileResponse, Http404
from django.shortcuts import render, get_object_or_404
from django.urls import reverse
import os
# ------------------------VERIFY-EMAIL-------------------
verification_codes = {}
# ------------------REST-FRAMEWORK-------------------
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import* 
from rest_framework.permissions import IsAuthenticated



# Create your views here.
def register(request):
    """ User Registration """
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        role = request.POST.get("role")

        # Check if user already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered. Please login.")
            return redirect("login")

        # Hash password before saving
        hashed_password = make_password(password)

        # Save user with is_verified=False
        user = User.objects.create(name=name, 
                                   email=email, 
                                   password=hashed_password,
                                   role=role)

        # Generate OTP
        code = str(random.randint(100000, 999999))
        verification_codes[email] = code

        # Send verification email
        try:
            send_mail(
                "Verify Your Email",
                f"Your verification code is: {code}",
                'noreply.birchacadamic@gmail.com',
                [email],
                fail_silently=False,
            )
            request.session["email"] = email  # Store email in session
            messages.success(request, "Verification code sent to your email.!")
            return redirect("verify_email")

        except Exception as e:
            messages.error(request, f"Error sending email: {str(e)}")
            return redirect("register")

    return render(request, "register.html")

def send_verification_email(request):
    if request.method == "POST":
        email = request.POST.get("email")
        code = str(random.randint(100000, 999999))
        verification_codes[email] = code

        send_mail(
            "Your Verification Code",
            f"Your Verification Code is {code}",
            'noreply.birchacadamic@gmail.com',
            [email],
            fail_silently=False,
        )

        request.session['email'] = email
        return redirect("verify_email")

    return render(request, "send_email.html")

def verify_email(request):
    email = request.session.get("email")

    if request.method == "POST":
        entered_code = request.POST.get("code")
        if verification_codes.get(email) == entered_code:
            messages.success(request, "Email verified successfully!")
            return redirect("login")
        else:
            messages.error(request,"Invalid verification code. please try again.")

    return render(request,"verify_email.html")

# def register(request):
#     if request.method == 'POST':
#         name = request.POST['name']
#         email = request.POST['email']
#         password = make_password(request.POST['password'])
#         role = request.POST['role']

#         if User.objects.filter(email=email).exists():
#             con = {
#                 'rid' : "This email is already registered.."
#             }
#             return render(request, 'register.html', con)
        
#         uid = User.objects.create(name=name, 
#                                   email=email, 
#                                   password=password,
#                                   role=role) 
#         uid.save()

#         return redirect('login')
#     return render(request, 'register.html')

# def register(request):
#     if request.POST:
#         name = request.POST['name']
#         email = request.POST['email']
#         password = make_password(request.POST['password'])  # Hash the password
#         role = request.POST['role']

#         uid = User.objects.create(
#             name=name, email=email, password=password, role=role)

#         return redirect('login')
#         if uid.role == 'reviewer':
#             return redirect('reviewers_login')
#         elif uid.role == 'editor':
#             return redirect('editors_login')
#         elif uid.role == 'admin':
#             return redirect('admin_login')
#         elif uid.role == 'user':
#             return redirect('user_login')

#           return render(request, "register.html")
#     else:
#         return render(request,"register.html")

def login(request):
    if 'email' in request.session:
        uid = User.objects.get(email=request.session['email'])
        con = {
            'uid': uid
        }
        return render(request, "index.html", con)
    else:
        if request.method == 'POST':
            email = request.POST.get('email')
            password = request.POST.get('password')
            name = request.POST.get('name')
            role = request.POST.get('role')  
            try:
                uid = User.objects.get(email=email)

                if check_password(password, uid.password):
                    if uid.role == role:
                        request.session['email'] = uid.email

                        if uid.role == 'editor':
                            return redirect('editors_login')
                        elif uid.role == 'reviewer':
                            return redirect('reviewers_login')
                        elif uid.role == 'user':
                            return redirect('user_login')
                        elif uid.role == 'admin':
                            return redirect('admin_login')
                    else:
                        # con = {
                        #     'eid': f"Incorrect role selected for {email}. your selected role is {role}. Please select the correct role."
                        # }
                        messages.error(request, f"Incorrect role selected for {email}. your selected role is {role}. Please select the correct role.")
                        return render(request, "login.html")
                else:
                    # con = {
                    #     'eid': "Invalid Password..!"
                    # }
                    messages.error(request, "Invalid Password !!")
                    return render(request, "login.html")
            except User.DoesNotExist:
                # con = {
                #     'eid': "You are not registered, please register."
                # }
                messages.error(request, "You are not registered, please register.")
                return render(request, "register.html")    
        else:
            return render(request, "login.html")

# def login(request):
#     if 'email' in request.session:
#         uid = User.objects.get(email=request.session['email'])
#         con = {
#             'uid': uid
#         }
#         return render(request, "index.html", con)
#     else:
#         if request.method == 'POST':
#             email = request.POST['email']
#             password = request.POST['password']
#             name = request.POST['name']
#             role = request.POST['role']

#             try:
#                 uid = User.objects.get(email=email, 
#                                        name=name)

#                 if check_password(password, uid.password):
#                     request.session['email'] = uid.email

#                     if uid.role != role:
#                         uid.role = role
#                         uid.save()

#                     if uid.role == 'editor':
#                         return redirect('editors_login')
#                     elif uid.role == 'reviewer':
#                         return redirect('reviewers_login')
#                     elif uid.role == 'user':
#                         return redirect('user_login')
#                     elif uid.role == 'admin':
#                         return redirect('admin_login')
#                     else:
#                         return redirect('index')
#                 else:
#                     con = {
#                         'eid': "Invalid Password..!"
#                     }
#                     return render(request, "login.html", con)
#             except User.DoesNotExist:
#                 con = {
#                     'eid': "you are not registered please register."
#                 }
#                 return render(request, "register.html", con)    
#         else:
#             return render(request, "login.html")

def forget_password(request):
    if request.POST:
        email = request.POST['email']
        otp = random.randint(1111,9999)

        try:
            uid = User.objects.get(email=email)
            uid.otp = otp
            uid.save()

            send_mail("forget_password","your otp is"+str(otp),'noreply.birchacadamic@gmail.com',[email])
            con = {
                'email' : email
            }
            return render(request,'confirm_password.html',con)
        except:
            # con = {
            #     'eid' : "Invalid Email"
            # }
            messages.error(request, "Invalid Email !!")
            return render(request,'forget_password.html')
    else:
        return render(request,'forget_password.html')

def confirm_password(request):
        if request.POST:
            email = request.POST['email']
            otp = request.POST['otp']
            new_password = request.POST['new_password']
            confirm_password = request.POST['confirm_password']

            uid = User.objects.get(email=email)

            # try:
            #     uid = User.objects.get(email=email)

            if str(uid.otp) == otp:
                if new_password == confirm_password:
                    uid.password = make_password(new_password)
                    uid.save()

                    con = {
                        'email' : email,
                        'uid' : uid
                        }
                    return render(request,'login.html',con)
                else:
                    con = {
                        'email' : email,
                        # 'oid' : "Invalid Confirm Password.."
                        }
                    messages.error(request, "Invalid Confirm Password !!")
                    return render(request,'confirm_password.html',con)
            else:
                con = {
                    'email' : email,
                    # 'oid' : "Invalid OTP.."
                    }
                messages.error(request, "Invalid OTP !!")
                return render(request,'confirm_password.html',con)
                
            # except User.DoesNotExist:
                # return render(request, 'index.html', {'error': "User does not exist."})
        else:
            return render(request,'confirm_password.html')

def logout(request):
    if 'email' in request.session:
        del request.session['email']
        messages.info(request, "You have been logged out.")
    return redirect('login')
    
def contact(request):
    if request.POST:
        name = request.POST['name']
        email = request.POST['email']
        subject = request.POST['subject']
        message = request.POST['message']
        cuid = Contact.objects.create(name=name,
                                      email=email,
                                      subject=subject,
                                      message=message)
        # con={
        #     'cuid':"successfully added data.."
        # }
        messages.info(request, "You have been logged out.")
        return render(request,"contact.html")
    else:
        return render(request,'contact.html')

def index (request):
        return render(request,'index.html')

def book_home(request):
        return render(request,'book_home.html')

def news1(request):
    return render(request,'news1.html')

def news2(request):
    return render(request,'news2.html')

def news3(request):
    return render(request,'news3.html')

def news4(request):
    return render(request,'news4.html')

def pnews1(request):
    return render(request,'pnews1.html')

def pnews2(request):
    return render(request,'pnews2.html')

def pnews3(request):
    return render(request,'pnews3.html')

def pnews4(request):
    return render(request,'pnews4.html')

def books(request, letter=None):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        upload = request.FILES.get('upload')

        Books.objects.create(title=title, 
                             author=author, 
                             upload=upload)
        return redirect('books')

    if request.GET.get('download'):
        try:
            book_id = request.GET.get('download')
            book = Books.objects.get(id=book_id)
            response = FileResponse(open(book.upload.path, 'rb'))
            response['Content-Disposition'] = f'attachment; filename="{book.upload.name}"'
            return response
        except Books.DoesNotExist:
            raise Http404("Book not found")
        except Exception as e:
            raise Http404("File error")

    if letter:
        if letter == 'all':
            book_list = Books.objects.all()
        elif letter == '_':
            book_list = Books.objects.filter(title__istartswith='0')
        else:
            book_list = Books.objects.filter(title__istartswith=letter.upper())
    else:
        book_list = Books.objects.all()

    paginator = Paginator(book_list, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'books.html', {'book_list': book_list, 'page_obj': page_obj, 'letter': letter})

def book_home(request):
    return render(request,'book_home.html')

# def search(request):
#     course_title = request.GET['course_title']
#     if course_title:
#         cid = Courses.objects.filter(title__contains=course_title)
#         con={
#             'cid' : cid
#         }
#         return render(request,'courses.html', con)
#     else:
#         return render(request,'courses.html')

def search(request):
    course_title = request.GET['course_title']
    if course_title:
        cid = Courses.objects.filter(title__contains=course_title)
        con={
            'cid' : cid
        }
        return render(request,'diploma.html', con)
    else:
        return render(request,'diploma.html')

def courses(request):
    # cid = Courses.objects.all()
    # if request.POST:
    #     title = request.POST['title']
    #     description = request.POST['description']
      
    #     cid = Courses.objects.create(title=title,
    #                                 description = description)
    #     return redirect('courses')
    # else:
    #     return render(request,'courses.html',{'cid':cid})
    return render(request,'courses.html')

def interview(request):
    return render(request,'interview.html')

def presentation(request):
    return render(request,"presentation.html")

def presentation_intro(request):
    return render(request, 'presentation_intro.html')

def section1(request):
    return render(request, 'section1.html')

def section2(request):
    return render(request, 'section2.html')

def conclusion(request):
    return render(request, 'conclusion.html')

def conference(request):
    # if request.method == 'POST':
    #     title = request.POST['title']
    #     event_type = request.POST['event_type']
    #     description = request.POST['description']
    #     date = request.POST['date']
    #     time = request.POST['time']

    # eid = Event.objects.create(title=title,
    #                            event_type=event_type,
    #                            description=description,
    #                            date=date,
    #                            time=time)
    # eid.save()

    # event = Event.objects.create(
    # title='Django Conference',
    # description='A conference about Django and web development',
    # date=date(2024, 9, 20),  # Year, Month, Day
    # time=time(10, 0),  # 10:00 AM
    # event_type='conference'
    # )
    # event.save()

    event_type = request.GET.get('type', 'all')
    if event_type == 'all':
        events = Event.objects.all() 
    else:
        events = Event.objects.filter(event_type=event_type) 
    
    return render(request, 'conference.html', {'events': events, 'selected_type': event_type})

def register_event(request):
    event_type = request.GET.get('event_type', 'Conference')
    event_title = request.GET.get('event_title', 'Unknown')

    if request.method == 'POST':
        event_type = request.POST.get('event_type')
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        event_title = request.POST.get('event_title')
        
        erid = EventRegistration.objects.create(event_type=event_type,
                                              name=name,
                                              email=email,
                                              phone=phone,
                                              event_title=event_title)
        erid.save()
        
        return redirect('index')
    
    return render(request, 'register_event.html', {'event_type': event_type,'event_title': event_title})

@login_required
def redem(request):
    error = None
    success = None
    if request.method == 'POST':
        logger.debug(f"POST data: {request.POST}")

        # Use .get() to avoid MultiValueDictKeyError
        code = request.POST.get('code', '').strip()
        logger.debug(f"Received code: {code}")
        if not code:
            error = 'Please enter a code.'
        else:
            try:
                rid = Redem.objects.get(code=code)
                logger.debug(f"Found redemption code: {rid}")

                if rid.redeemed:
                    error = 'Code has already been redeemed.'
                else:
                    rid.redeemed = True
                    rid.redeemed_by = request.user
                    rid.redeemed_at = timezone.now()
                    rid.save()
                    logger.debug(f"Redemption code updated: {rid}")
                    success = 'Code redeemed successfully!'
            except Redem.DoesNotExist:
                logger.debug(f"Redemption code not found: {code}")
                error = 'Invalid code.'
    return render(request, 'redem.html', {'error': error, 'success': success})

def generate_redeem_code(length=8):
    characters = string.ascii_uppercase + string.digits
    redeem_code = ''.join(random.choice(characters) for _ in range(length))
    return redeem_code
code = generate_redeem_code()
print(f"Generated Redeem Code: {code}")

def enrollform(request):
    if request.POST:
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        address = request.POST['address']
        date_of_birth = request.POST['date_of_birth']
        gender = request.POST['gender']
        city = request.POST['city']
        state = request.POST['state']
        country = request.POST['country']
        pincode = request.POST['pincode']
        email = request.POST['email']
        mobile = request.POST['mobile']
        course = request.POST['course']

        enid = Enrollform.objects.create(first_name=first_name,
                                         last_name=last_name,
                                         address=address,
                                         date_of_birth=date_of_birth,
                                         gender=gender,
                                         city = city,
                                         state=state,
                                         country=country,
                                         pincode=pincode,
                                         email=email,
                                         mobile=mobile,
                                         course=course)
        con = {
            # 'enid' : "Successfully added data..",
            'selected course' : course
        }
        messages.success(request, "Successfully added data..!")
        return render(request,"enrollform.html",con)
    else:
        return render(request,'enrollform.html')

def submit_your_research(request):
    return render(request,'submit_your_research.html')

def my_submissions(request):
    return render(request,'my_submissions.html')

def article_guidelines(request):
    return render(request,'article_guidelines.html')

def article_guidelines_new(request):
    return render(request,'article_guidelines_new.html')

def data_guidelines(request):
    return render(request,'data_guidelines.html')

def poster_slides(request):
    return render(request,'poster_slides.html')

def document_guidelines(request):
    return render(request,'document_guidelines.html')

def article_processing_charges(request):
    return render(request,'article_processing_charges.html')

def peer_review(request):
    return render(request,'peer_review.html')

def peer_reviewing_tips(request):
    return render(request,'peer_reviewing_tips.html')    

def find_article_reviewers(request):
    return render(request,'find_article_reviewers.html')

def how_it_works(request):
    return render(request,'how_it_works.html')

def reviewers(request):
    return render(request,'reviewers.html')

def editors(request):
    return render(request,'editors.html')

def incentives(request):
    return render(request,'incentives.html')                

def policies(request):
    return render(request,'policies.html')

def news_room(request):
    return render(request,'news_room.html')

def editors_login(request):
    return render(request,'editors_login.html')

def reviewers_login(request):
    return render(request,'reviewers_login.html')

def user_login(request):
    return render(request,'user_login.html')

def admin_login(request):
    return render(request,'admin_login.html')

def membership(request):
    return render(request,'membership.html')
    
def diploma(request):
    return render(request,'diploma.html')

def certificate(request):
    return render(request,'certificate.html')

def Associate_degree(request):
    return render(request,'Associate_degree.html')

def journals(request, letter=None):
    journals = Journal.objects.all().order_by('-id')  # or filter by current issue
    current_issue = Journal.objects.order_by('-publication_date').first()
    # archives = Archive.objects.select_related('journals').all()
    archives = Journal.objects.all().order_by('-id')

    search_query = request.GET.get('search', '')  # For search
    letter = request.GET.get('letter', '')

    if search_query:
        journals = journals.filter(title__icontains=search_query)

    elif letter:  # For A- Z letters
        if letter == 'all':
            journals = journals
        elif letter == '_':
            journals = journals.filter(title__regex=r'^[0-9]')
        else:
            journals = journals.filter(title__istartswith=letter)

    # Paginate archives
    archive_paginator = Paginator(archives, 6)
    archive_page_number = request.GET.get('archive_page')
    archive_page_obj = archive_paginator.get_page(archive_page_number)

    # Pagination for journal list
    # journal_paginator = Paginator(journal_detail, 6)
    # page_number = request.GET.get('page')
    # journal_page_obj = journal_paginator.get_page(page_number)

    return render(request, 'journals.html', {
        'search_query': search_query,
        'journals':journals,
        'current_issue': current_issue, 
        # 'page_obj': journal_page_obj, 
        'archive_page_obj': archive_page_obj,
        # 'letter': letter,
    
        'archives': archives,
    })

# def journals(request, issue_id=None):
#     search_query = request.GET.get('search', '')
#     letter = request.GET.get('letter', '')

#     # Current issue or selected archive
#     if issue_id:
#         current_issue = get_object_or_404(Journal, id=issue_id)
#     else:
#         current_issue = Journal.objects.order_by('-publication_date').first()

#     # Filter archives
#     archives = Journal.objects.exclude(id=current_issue.id).order_by('-id') if current_issue else Journal.objects.all().order_by('-id')

#     # Apply search or letter filter
#     if search_query:
#         archives = archives.filter(title__icontains=search_query)
#     elif letter:
#         if letter == 'all':
#             archives = archives
#         elif letter == '_':
#             archives = archives.filter(title__regex=r'^[0-9]')
#         else:
#             archives = archives.filter(title__istartswith=letter)

#     # Paginate archives
#     archive_paginator = Paginator(archives, 6)
#     archive_page_number = request.GET.get('archive_page')
#     archive_page_obj = archive_paginator.get_page(archive_page_number)

#     context = {
#         'current_issue': current_issue,
#         'archive_page_obj': archive_page_obj,
#         'search_query': search_query,
#         'letter': letter,
#     }
#     return render(request, 'journals.html', context)

def journal_detail(request, pk):
    journal = get_object_or_404(Journal, pk=pk)
    # current_issues = Journal.objects.filter
    # archives = Journal.objects.filter
    archives = Journal.objects.all().order_by('-id')
    
    context = {
        # 'current_issues': current_issues,
        'archives': archives,
        'journal': journal,
    }
    return render(request, 'journals.html', context)

def download_pdf(request, journal_id):
    journal_article = JournalArticle.objects.get(pk=journal_id)
    file_path = journal_article.pdf.path
    
    with open(file_path, 'rb') as f:
        response = HttpResponse(f.read(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{journal_article.title}.pdf"'
        return response

def view_html(request, journal_id):
    journal = get_object_or_404(JournalArticle, id=journal_id)
    return render(request, 'view_html.html', {'journal': journal})

def view_abstract(request, journal_id):
    journal = get_object_or_404(JournalArticle, id=journal_id)
    return render(request, 'view_abstract.html', {'abstract': journal.abstract})

def view_thumbnails(request, journal_id):
    document = get_object_or_404(JournalArticle, id=journal_id)
    return render(request, 'thumbnails_view.html', {'document': document})

def related_content(request, journal_id):
    document = get_object_or_404(JournalArticle, id=journal_id)
    return render(request, 'related_content.html', {'document': document})

# def supplemental_material(request, journal_id):
#     document = get_object_or_404(JournalArticle, id=journal_id)
#     return render(request, 'supplemental_material.html', {'document': document})

def supplemental_material(request, journal_id):
    journal_article = JournalArticle.objects.get(pk=journal_id)
    file_path = journal_article.supplemental_material.path
    
    with open(file_path, 'rb') as f:
        response = HttpResponse(f.read(), content_type='application/supplementals')
        response['Content-Disposition'] = f'attachment; filename="{journal_article.title}.pdf"'
        return response
    
# -------------------REST-FRAMEWORK VIEWS CODE----------------------

class user_view(APIView):
    permission_classes = [IsAuthenticated]       # for Secure API

    def get(self, request, id=None):
        if id:
            try:
                uid = User.objects.get(id=id)
                serializer = User_serializer(uid)
                return Response({'status': 'success', 'data': serializer.data})
            except:
                return Response({'status': 'Invalid..'})
        else:
            uid = User.objects.all()
            serializer = User_serializer(uid, many=True)
            return Response({'status': 'success', 'data': serializer.data})
        
class contact_view(APIView):
    permission_classes = [IsAuthenticated]              # for Secure API

    def get(self, request, id=None):
        if id:
            try:
                cid = Contact.objects.get(id=id)
                serializer = Contact_serializer(cid)
                return Response({'status': 'success', 'data': serializer.data})
            except Contact.DoesNotExist:
                return Response({'status': 'fail', 'message': 'User not found'}, status=404)
        else:
            cid = Contact.objects.all()
            serializer = Contact_serializer(cid, many=True)
            return Response({'status': 'success', 'data': serializer.data})
        