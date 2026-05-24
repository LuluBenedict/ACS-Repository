from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.contrib.auth.models import User
from django.conf import settings
from django.urls import reverse

def send_invitation_email(invited_by, invited_user, workspace):
    """Send email invitation to join workspace"""
    
    subject = f'Invitation to join workspace: {workspace.name}'
    
    # HTML email template
    html_message = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: 'Segoe UI', Arial, sans-serif;
                line-height: 1.6;
                color: #333;
            }}
            .container {{
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .header {{
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 30px;
                text-align: center;
                border-radius: 10px 10px 0 0;
            }}
            .content {{
                background: #f8f9fa;
                padding: 30px;
                border-radius: 0 0 10px 10px;
            }}
            .btn {{
                display: inline-block;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 12px 30px;
                text-decoration: none;
                border-radius: 8px;
                margin: 20px 0;
            }}
            .footer {{
                text-align: center;
                padding: 20px;
                font-size: 12px;
                color: #999;
            }}
            .workspace-details {{
                background: white;
                padding: 15px;
                border-radius: 8px;
                margin: 15px 0;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🎉 Workspace Invitation</h1>
            </div>
            <div class="content">
                <p>Dear <strong>{invited_user.username}</strong>,</p>
                
                <p><strong>{invited_by.username}</strong> has invited you to join the workspace:</p>
                
                <div class="workspace-details">
                    <h2 style="color: #667eea; margin: 0;">📁 {workspace.name}</h2>
                    <p style="margin-top: 10px;">{workspace.description|default:"No description provided"}</p>
                    <hr>
                    <p><strong>🏷️ Domain:</strong> {workspace.get_iuc_domain_display}</p>
                    <p><strong>👑 Created by:</strong> {workspace.created_by.username}</p>
                    <p><strong>👥 Current members:</strong> {workspace.members.count}</p>
                </div>
                
                <div style="text-align: center;">
                    <a href="http://127.0.0.1:8000/collaboration/{workspace.id}/" class="btn">
                        🔗 Join Workspace
                    </a>
                </div>
                
                <p>Or copy and paste this link:</p>
                <p><code>http://127.0.0.1:8000/collaboration/{workspace.id}/</code></p>
                
                <p>If you don't have an account yet, please register first at:</p>
                <p><code>http://127.0.0.1:8000/accounts/register/</code></p>
                
                <p>Best regards,<br>
                <strong>ACS Research Hub Team</strong></p>
            </div>
            <div class="footer">
                <p>&copy; 2025 African Centre for Sustainable Cities Studies</p>
                <p>This is an automated message, please do not reply.</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    # Plain text version
    plain_message = f"""
    Invitation to join workspace: {workspace.name}
    
    {invited_by.username} has invited you to join the workspace: {workspace.name}
    
    Workspace Details:
    - Name: {workspace.name}
    - Description: {workspace.description|default:"No description"}
    - Domain: {workspace.get_iuc_domain_display}
    - Created by: {workspace.created_by.username}
    
    Click the link below to join:
    http://127.0.0.1:8000/collaboration/{workspace.id}/
    
    If you don't have an account, please register at:
    http://127.0.0.1:8000/accounts/register/
    """
    
    try:
        send_mail(
            subject,
            plain_message,
            settings.DEFAULT_FROM_EMAIL,
            [invited_user.email],
            html_message=html_message,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False


def send_welcome_email(user):
    """Send welcome email to new user"""
    
    subject = 'Welcome to ACS Research Hub! 🎉'
    
    html_message = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: 'Segoe UI', Arial, sans-serif;
                line-height: 1.6;
                color: #333;
            }}
            .container {{
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .header {{
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 30px;
                text-align: center;
                border-radius: 10px 10px 0 0;
            }}
            .content {{
                background: #f8f9fa;
                padding: 30px;
                border-radius: 0 0 10px 10px;
            }}
            .btn {{
                display: inline-block;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 12px 30px;
                text-decoration: none;
                border-radius: 8px;
                margin: 20px 0;
            }}
            .feature {{
                display: inline-block;
                width: 30%;
                text-align: center;
                margin: 10px 1%;
            }}
            .footer {{
                text-align: center;
                padding: 20px;
                font-size: 12px;
                color: #999;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Welcome to ACS Research Hub! 🚀</h1>
            </div>
            <div class="content">
                <p>Dear <strong>{user.username}</strong>,</p>
                
                <p>Your account has been successfully created on the ACS Research Data Management Platform.</p>
                
                <h3>What you can do:</h3>
                <div style="text-align: center;">
                    <div class="feature">
                        <div style="font-size: 30px;">📤</div>
                        <p>Upload Datasets</p>
                    </div>
                    <div class="feature">
                        <div style="font-size: 30px;">🤝</div>
                        <p>Collaborate</p>
                    </div>
                    <div class="feature">
                        <div style="font-size: 30px;">📊</div>
                        <p>Track Progress</p>
                    </div>
                </div>
                
                <div style="text-align: center;">
                    <a href="http://127.0.0.1:8000/" class="btn">
                        Get Started →
                    </a>
                </div>
                
                <p>Best regards,<br>
                <strong>ACS Research Hub Team</strong></p>
            </div>
            <div class="footer">
                <p>&copy; 2025 African Centre for Sustainable Cities Studies</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    plain_message = f"""
    Welcome to ACS Research Hub!
    
    Your account has been successfully created.
    
    Login at: http://127.0.0.1:8000/
    
    Features:
    - Upload research datasets
    - Collaborate with researchers
    - Track milestones and progress
    """
    
    try:
        send_mail(
            subject,
            plain_message,
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            html_message=html_message,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False


def send_workspace_joined_email(user, workspace):
    """Send email when user joins a workspace"""
    
    subject = f'You have joined {workspace.name} workspace'
    
    html_message = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: 'Segoe UI', Arial, sans-serif;
                line-height: 1.6;
                color: #333;
            }}
            .container {{
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .header {{
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 30px;
                text-align: center;
                border-radius: 10px 10px 0 0;
            }}
            .content {{
                background: #f8f9fa;
                padding: 30px;
                border-radius: 0 0 10px 10px;
            }}
            .btn {{
                display: inline-block;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 12px 30px;
                text-decoration: none;
                border-radius: 8px;
                margin: 20px 0;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>✅ Workspace Joined!</h1>
            </div>
            <div class="content">
                <p>Dear <strong>{user.username}</strong>,</p>
                
                <p>You have successfully joined the workspace:</p>
                
                <div style="background: white; padding: 20px; border-radius: 10px; margin: 15px 0;">
                    <h2 style="color: #667eea; margin: 0;">📁 {workspace.name}</h2>
                    <p>{workspace.description|default:"No description"}</p>
                </div>
                
                <div style="text-align: center;">
                    <a href="http://127.0.0.1:8000/collaboration/{workspace.id}/" class="btn">
                        Go to Workspace →
                    </a>
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    
    try:
        send_mail(
            subject,
            f"You have joined workspace: {workspace.name}",
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            html_message=html_message,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False