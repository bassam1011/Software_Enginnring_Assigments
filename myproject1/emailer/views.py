# emailer/views.py
from django.core.mail import EmailMessage
from django.shortcuts import render
from django.conf import settings
from datetime import datetime
from .forms import EmailForm
from django.template.loader import render_to_string

def send_email(request):
    current_date = datetime.now().strftime('%Y-%m-%d')
    if request.method == 'POST':
        form = EmailForm(request.POST)
        if form.is_valid():
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            recipient = form.cleaned_data['recipient']

            # استخدم اسم المرسل من settings.py
            sender_name = "Eng. Malek Almosanif"  # استخراج الاسم من البريد الإلكتروني

            # تحميل القالب HTML مع إضافة اسم المرسل
            html_message = render_to_string('emailer/send_email_template.html', {
                'username': sender_name,  # استخدم اسم المرسل
                'message': message,
                'subject': subject,
                'current_date': current_date,
            })

            # إرسال البريد الإلكتروني مع HTML
            email_message = EmailMessage(
                subject,
                message,  # الرسالة النصية العادية
                settings.DEFAULT_FROM_EMAIL,
                [recipient],
            )
            email_message.content_subtype = 'html'  # تحديد أن الرسالة HTML
            email_message.body = html_message  # تعيين محتوى البريد الإلكتروني كـ HTML
            email_message.send(fail_silently=False)

            return render(request, 'emailer/email_sent.html', {'current_date': current_date})

    else:
        form = EmailForm()

    return render(request, 'emailer/send_email.html', {'form': form, 'current_date': current_date})
