from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass


def check_overdue_loans():
    try:
        _now_date = timezone.now().date()
        loans = Loan.objects.filter(
            is_returned=False,
            due_date__lt=_now_date
        )
        if not loans:
            return
        
        emails = list(loans.values_list('member__user__email'), flat=True)
        send_mail(
            subject='Book Loaned Over due date',
            message=f'Hi! \n This email is a friendly reminder about the book you have took loaned with us.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=emails,
            fail_silently=False,
        )        
    except Exception as error:
        print(error)