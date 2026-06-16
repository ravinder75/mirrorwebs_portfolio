"""
Mirrorwebs Web API — Email Notification Service.
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import logging
from app.core.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


def send_contact_email(first_name: str, last_name: str, email: str, subject: str, message: str) -> None:
    """Send an HTML format email with contact form details to the company address."""
    # Check if SMTP details are defined
    if not settings.smtp_server or not settings.smtp_user or not settings.smtp_password:
        logger.warning(
            "SMTP settings not fully configured (SMTP_SERVER, SMTP_USER, SMTP_PASSWORD). "
            "Skipping email delivery."
        )
        return

    try:
        # Create email message container
        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"New Contact Message: {subject}"
        msg["From"] = settings.smtp_from
        msg["To"] = settings.smtp_to
        msg["Reply-To"] = email

        # HTML template body
        html_content = f"""
        <html>
            <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f6f9fc; padding: 20px; color: #333333;">
                <div style="max-width: 600px; margin: 0 auto; background-color: #ffffff; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); overflow: hidden; border: 1px solid #e1e8ed;">
                    <!-- Header -->
                    <div style="background: linear-gradient(135deg, #07091a 0%, #0c0f30 100%); padding: 30px; text-align: center;">
                        <h1 style="color: #00e5ff; margin: 0; font-size: 24px; font-weight: 800; letter-spacing: 0.5px;">MIRRORWEBS</h1>
                        <p style="color: #ffffff; opacity: 0.8; margin: 5px 0 0 0; font-size: 14px;">New Message Received</p>
                    </div>
                    
                    <!-- Content -->
                    <div style="padding: 30px; line-height: 1.6;">
                        <h3 style="color: #0c0f30; margin-top: 0; font-size: 18px; border-bottom: 1px solid #f0f3f6; padding-bottom: 10px;">Contact Inquiry Details</h3>
                        
                        <table style="width: 100%; border-collapse: collapse; margin-bottom: 20px;">
                            <tr>
                                <td style="padding: 8px 0; font-weight: bold; color: #657786; width: 120px; vertical-align: top;">From:</td>
                                <td style="padding: 8px 0; color: #0c0f30;">{first_name} {last_name}</td>
                            </tr>
                            <tr>
                                <td style="padding: 8px 0; font-weight: bold; color: #657786; vertical-align: top;">Email:</td>
                                <td style="padding: 8px 0; color: #00e5ff; font-weight: 600;">
                                    <a href="mailto:{email}" style="color: #00e5ff; text-decoration: none;">{email}</a>
                                </td>
                            </tr>
                            <tr>
                                <td style="padding: 8px 0; font-weight: bold; color: #657786; vertical-align: top;">Subject:</td>
                                <td style="padding: 8px 0; color: #0c0f30; font-weight: 600;">{subject}</td>
                            </tr>
                        </table>
                        
                        <div style="background-color: #f8fafc; border-left: 4px solid #7c4dff; padding: 20px; border-radius: 4px; margin-top: 10px;">
                            <p style="margin: 0; font-weight: bold; color: #657786; font-size: 13px; margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.5px;">Message Body</p>
                            <p style="margin: 0; color: #333333; white-space: pre-wrap; font-size: 14.5px;">{message}</p>
                        </div>
                    </div>
                    
                    <!-- Footer -->
                    <div style="background-color: #f8fafc; padding: 20px; text-align: center; border-top: 1px solid #f0f3f6; font-size: 12px; color: #8899a6;">
                        <p style="margin: 0 0 5px 0;">This is an automated notification from the Mirrorwebs Contact Portal.</p>
                        <p style="margin: 0;">&copy; {datetime.now().year if hasattr(datetime, "now") else 2026} Mirrorwebs. All rights reserved.</p>
                    </div>
                </div>
            </body>
        </html>
        """
        msg.attach(MIMEText(html_content, "html"))

        # Connect and send
        server = smtplib.SMTP(settings.smtp_server, settings.smtp_port)
        if settings.smtp_port == 587:
            server.starttls()
        server.login(settings.smtp_user, settings.smtp_password)
        server.sendmail(settings.smtp_from, [settings.smtp_to], msg.as_string())
        server.quit()
        logger.info(f"Successfully sent contact email notification to {settings.smtp_to}")
    except Exception as e:
        logger.error(f"Failed to send contact notification email: {e}")
