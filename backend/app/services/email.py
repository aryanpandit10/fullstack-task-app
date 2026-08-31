import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from app.core.config import settings
from app.core.logger import logger


def _send_smtp_email(to_email: str, subject: str, html_content: str) -> None:
    """Sends real email over SMTP with clean error handling and console fallback."""
    if not settings.SMTP_USER or not settings.SMTP_PASSWORD:
        logger.warning("SMTP credentials not configured in .env. Logging email to console only.")
        print(f"\n======== [DEV OTP EMAIL LOG] ========")
        print(f"TO: {to_email}")
        print(f"SUBJECT: {subject}")
        print(f"=====================================\n")
        return

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = f"{settings.EMAILS_FROM_NAME} <{settings.EMAILS_FROM_EMAIL or settings.SMTP_USER}>"
        msg["To"] = to_email

        html_part = MIMEText(html_content, "html")
        msg.attach(html_part)

        server = smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT, timeout=10)
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(settings.SMTP_USER.strip(), settings.SMTP_PASSWORD.strip().replace(" ", ""))
        server.sendmail(
            settings.EMAILS_FROM_EMAIL or settings.SMTP_USER,
            to_email,
            msg.as_string(),
        )
        server.quit()
        logger.info(f"Successfully delivered email to {to_email}")
    except Exception as e:
        logger.error(f"SMTP Error dispatching email to {to_email}: {str(e)}")
        print(f"\n⚠️ SMTP Delivery Failed: {str(e)}")
        print(f"Check that 2-Step Verification is ON and a 16-letter App Password was generated.\n")


def send_welcome_email(email_to: str, user_name: str) -> None:
    subject = "Welcome to TaskFlow Hub!"
    body = f"""
    <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background: #f8fafc; color: #0f172a; padding: 32px; border-radius: 16px; border: 1px solid #e2e8f0; max-width: 480px; margin: 0 auto;">
        <div style="margin-bottom: 20px;">
            <span style="background: #4f46e5; color: #ffffff; padding: 6px 12px; border-radius: 8px; font-weight: bold; font-size: 14px;">TaskFlow</span>
        </div>
        <h2 style="color: #1e293b; font-size: 20px; font-weight: 700; margin: 0 0 10px 0;">Welcome, {user_name}! 👋</h2>
        <p style="color: #64748b; font-size: 14px; margin: 0 0 24px 0; line-height: 1.5;">
            Your account has been created successfully. You can now manage your projects, tasks, and workflows seamlessly.
        </p>
        <div style="margin-top: 20px;">
            <a href="http://localhost:5173/login" style="background: #4f46e5; color: #ffffff; padding: 12px 20px; text-decoration: none; border-radius: 8px; font-weight: 600; font-size: 14px; display: inline-block;">Access Dashboard</a>
        </div>
    </div>
    """
    _send_smtp_email(email_to, subject, body)


def send_password_reset_otp_email(email_to: str, otp_code: str) -> None:
    subject = f"{otp_code} is your TaskFlow Password Reset Code"
    body = f"""
    <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background: #f8fafc; color: #0f172a; padding: 32px; border-radius: 16px; border: 1px solid #e2e8f0; max-width: 460px; margin: 0 auto;">
        <div style="margin-bottom: 20px;">
            <span style="background: #4f46e5; color: #ffffff; padding: 6px 12px; border-radius: 8px; font-weight: bold; font-size: 14px;">TaskFlow</span>
        </div>
        <h2 style="color: #1e293b; font-size: 20px; font-weight: 700; margin: 0 0 10px 0;">Reset Your Password</h2>
        <p style="color: #64748b; font-size: 14px; margin: 0 0 24px 0; line-height: 1.5;">
            We received a request to reset your password. Use the 6-digit verification code below to complete the reset:
        </p>
        
        <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 12px; padding: 18px; text-align: center; margin-bottom: 24px;">
            <span style="font-size: 36px; font-weight: 800; letter-spacing: 10px; color: #4f46e5; font-family: monospace;">{otp_code}</span>
        </div>

        <p style="color: #94a3b8; font-size: 12px; margin: 0; line-height: 1.5;">
            This verification code will expire in 10 minutes. If you did not request this, you can safely ignore this message.
        </p>
    </div>
    """
    _send_smtp_email(email_to, subject, body)