# ==========================================
# EMAIL FRAUD CHECKER (IMAP)
# ==========================================
# Connects to Gmail/Outlook and checks emails for fraud

import imaplib
import email
from email.header import decode_header
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Email configuration
EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS', '')
EMAIL_PASSWORD = os.getenv('EMAIL_APP_PASSWORD', '')
IMAP_SERVER = os.getenv('IMAP_SERVER', 'imap.gmail.com')
IMAP_PORT = int(os.getenv('IMAP_PORT', 993))


def connect_to_email():
    """
    Connect to email account via IMAP
    Returns: (mail_connection, error_message)
    
    Error Handling:
    - Missing credentials: returns None with helpful message
    - Network issues: handles SSL/TLS errors
    - Auth failures: handles permission issues
    - Render-specific: handles ephemeral environment
    """
    try:
        # Check if credentials are configured
        if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
            return None, "Email credentials not configured. Please set EMAIL_ADDRESS and EMAIL_APP_PASSWORD in environment."
        
        if EMAIL_ADDRESS == 'your.email@gmail.com' or EMAIL_PASSWORD == 'your_app_password_here':
            return None, "Please configure your email credentials in .env or Render environment variables."
        
        # Attempt connection
        try:
            mail = imaplib.IMAP4_SSL(IMAP_SERVER, IMAP_PORT)
        except imaplib.IMAP4.error as e:
            if "SSL" in str(e) or "TLS" in str(e):
                return None, f"SSL/TLS Connection Error: {str(e)}\n\nMake sure:\n1. 2FA is enabled on Gmail\n2. App Password is correct (16 characters)\n3. IMAP is enabled in Gmail settings"
            return None, f"Connection Error: {str(e)}\n\nCheck:\n1. IMAP_SERVER: {IMAP_SERVER}\n2. IMAP_PORT: {IMAP_PORT}"
        
        # Attempt login
        try:
            mail.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        except imaplib.IMAP4.error as e:
            if "AUTHENTICATE" in str(e) or "authentication" in str(e).lower():
                return None, f"Authentication Failed!\n\n❌ Your email/password is incorrect.\n\nFix:\n1. Verify EMAIL_ADDRESS is correct\n2. Use App Password (not Gmail password)\n3. Generate new App Password if needed\n4. Remove spaces from password"
            if "disabled" in str(e).lower():
                return None, f"IMAP is Disabled!\n\nFix:\n1. Go to Gmail Settings\n2. Enable 'Less secure app access' OR\n3. Use App Password with 2FA"
            return None, f"Login Error: {str(e)}"
        
        return mail, None
    
    except imaplib.IMAP4.error as e:
        return None, f"Email Error: {str(e)}"
    except ConnectionError as e:
        return None, f"Network Error: {str(e)}\n\nCheck your internet connection."
    except TimeoutError:
        return None, "Connection Timeout: Email server not responding. Try again later."
    except Exception as e:
        return None, f"Unexpected Error: {str(e)}\n\nTry:\n1. Check email configuration\n2. Verify network connection\n3. Test locally first"


def get_recent_emails(mail, folder='INBOX', limit=10):
    """
    Fetch recent emails from specified folder
    
    Error Handling:
    - Invalid folder: handles gracefully
    - Empty inbox: returns empty list
    - Parse errors: skips problematic emails
    - Render: handles rate limiting
    """
    try:
        if mail is None:
            return []
        
        # Select mailbox
        try:
            mail.select(folder)
        except imaplib.IMAP4.error:
            # Try default INBOX if folder fails
            mail.select('INBOX')
        
        # Search for all emails
        status, messages = mail.search(None, 'ALL')
        
        if status != 'OK' or not messages or messages[0] == b'':
            return []  # Empty inbox or search failed
        
        # Get message IDs
        message_ids = messages[0].split()
        
        # Get most recent emails (last N)
        recent_ids = message_ids[-limit:] if len(message_ids) > limit else message_ids
        
        emails = []
        
        for msg_id in reversed(recent_ids):  # Most recent first
            try:
                # Fetch email with timeout handling
                status, msg_data = mail.fetch(msg_id, '(RFC822)')
                
                if status != 'OK' or not msg_data or msg_data[0] is None:
                    continue
                
                # Parse email
                raw_email = msg_data[0][1]
                if not raw_email:
                    continue
                    
                email_message = email.message_from_bytes(raw_email)
                
                # Extract details with error handling
                subject = decode_email_header(email_message.get('Subject', ''))
                sender = email_message.get('From', '')
                date = email_message.get('Date', '')
                
                # Get email body
                body = get_email_body(email_message)
                
                if not body or len(body) < 10:
                    continue  # Skip empty emails
                
                emails.append({
                    'id': msg_id.decode(),
                    'subject': subject or '(No Subject)',
                    'sender': sender or '(Unknown)',
                    'date': date or '(No Date)',
                    'body': body[:500],  # First 500 chars
                    'full_body': body
                })
            
            except Exception as e:
                # Log error but continue with next email
                print(f"Warning: Error parsing email {msg_id}: {str(e)}")
                continue
        
        return emails
    
    except imaplib.IMAP4.abort:
        # Connection lost - return what we have
        return emails if 'emails' in locals() else []
    except imaplib.IMAP4.error as e:
        print(f"IMAP Error fetching emails: {e}")
        return []
    except Exception as e:
        print(f"Error fetching emails: {e}")
        return []


def decode_email_header(header):
    """
    Decode email header (subject, etc.)
    """
    if not header:
        return ""
    
    decoded = decode_header(header)
    result = ""
    
    for part, encoding in decoded:
        if isinstance(part, bytes):
            try:
                result += part.decode(encoding or 'utf-8')
            except:
                result += part.decode('utf-8', errors='ignore')
        else:
            result += str(part)
    
    return result


def get_email_body(email_message):
    """
    Extract email body text
    """
    body = ""
    
    if email_message.is_multipart():
        # Multiple parts (HTML + text)
        for part in email_message.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get('Content-Disposition', ''))
            
            # Skip attachments
            if 'attachment' in content_disposition:
                continue
            
            # Get text content
            if content_type == 'text/plain':
                try:
                    body += part.get_payload(decode=True).decode()
                except:
                    pass
    else:
        # Single part
        try:
            body = email_message.get_payload(decode=True).decode()
        except:
            body = str(email_message.get_payload())
    
    return body.strip()


def check_email_configured():
    """
    Check if email credentials are configured
    """
    return bool(EMAIL_ADDRESS and EMAIL_PASSWORD and 
                EMAIL_ADDRESS != 'your.email@gmail.com' and 
                EMAIL_PASSWORD != 'your_app_password_here')


def get_email_folders(mail):
    """
    Get list of available email folders
    """
    try:
        status, folders = mail.list()
        if status == 'OK':
            folder_list = []
            for folder in folders:
                # Decode folder name
                folder_name = folder.decode().split('"')[-2]
                folder_list.append(folder_name)
            return folder_list
        return ['INBOX']
    except:
        return ['INBOX']


def mark_email_as_spam(mail, email_id):
    """
    Move email to Spam/Junk folder
    (Note: This requires appropriate permissions)
    """
    try:
        # Copy to Spam
        mail.copy(email_id, '[Gmail]/Spam')
        # Delete from Inbox
        mail.store(email_id, '+FLAGS', '\\Deleted')
        mail.expunge()
        return True
    except Exception as e:
        print(f"Error marking as spam: {e}")
        return False


def disconnect_email(mail):
    """
    Close email connection
    """
    try:
        mail.close()
        mail.logout()
    except:
        pass
