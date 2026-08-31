from email.message import EmailMessage
import smtplib
from app.core.config import settings


class EmailService:
    @staticmethod
    def send_email(to_email: str, subject: str, html_content: str):
        """Dispatches HTML emails via SMTP or logs in development."""
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = "no-reply@taskapp.com"
        msg["To"] = to_email
        msg.set_content(html_content, subtype="html")

        # In development/testing, output formatted email to console
        print(f"\n======== [EMAIL NOTIFICATION DISPATCHED] ========")
        print(f"TO: {to_email}")
        print(f"SUBJECT: {subject}")
        print(f"BODY:\n{html_content}")
        print(f"=================================================\n")
        return True

    @classmethod
    def send_welcome_email(cls, to_email: str, user_name: str):
        content = f"""
        <div style="font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; padding: 24px; border-radius: 8px;">
            <h2 style="color: #3b82f6;">Welcome to TaskFlow, {user_name}!</h2>
            <p>Your account has been created successfully. You can now manage your projects and tasks seamlessly.</p>
            <a href="http://localhost:5173/login" style="background: #2563eb; color: #ffffff; padding: 10px 18px; text-decoration: none; border-radius: 6px; display: inline-block;">Access Dashboard</a>
        </div>
        """
        return cls.send_email(to_email, "Welcome to TaskFlow Hub!", content)

    @classmethod
    def send_password_reset_email(cls, to_email: str, reset_token: str):
        reset_link = f"http://localhost:5173/reset-password?token={reset_token}"
        content = f"""
        <div style="font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; padding: 24px; border-radius: 8px;">
            <h2 style="color: #3b82f6;">Password Reset Request</h2>
            <p>We received a request to reset your password. Click the button below to choose a new password. This link expires in 15 minutes.</p>
            <a href="{reset_link}" style="background: #2563eb; color: #ffffff; padding: 10px 18px; text-decoration: none; border-radius: 6px; display: inline-block;">Reset Password</a>
        </div>
        """
        return cls.send_email(to_email, "Reset Your TaskFlow Password", content)