import os
import base64
import re
from datetime import datetime, timedelta
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from email.message import EmailMessage

SCOPES = ['https://www.googleapis.com/auth/gmail.modify']
CLIENT_DIR = "../rmi-privet-google-client"
CREDENTIALS_PATH = os.path.join(CLIENT_DIR, "client_secret-my-google.com.json")
TOKEN_PATH = os.path.join(CLIENT_DIR, "token.json")

class GmailClient:
    def __init__(self):
        self.service = self.get_gmail_service()

    def get_gmail_service(self):
        creds = None
        if os.path.exists(TOKEN_PATH):
            creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)
        
        # Verify server-side validity of the token by forcing a refresh
        server_valid = False
        if creds:
            try:
                creds.refresh(Request())
                server_valid = True
            except Exception as refresh_error:
                print(f"[Gmail Client] Refresh failed: {refresh_error}. Token is invalid or revoked. Re-authenticating...")
                server_valid = False

        if not creds or not server_valid:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
            creds = flow.run_local_server(port=0)
            with open(TOKEN_PATH, 'w') as token:
                token.write(creds.to_json())
        
        return build('gmail', 'v1', credentials=creds)

    def fetch_unprocessed_emails(self):
        """Fetches emails from the last 7 days to ensure we find test emails,
        filtering out messages that are already marked with 'Processed_By_Agent'.
        """
        try:
            LABEL_NAME = "Processed_By_Agent"
            # Ensure label exists
            labels_results = self.service.users().labels().list(userId='me').execute()
            labels = labels_results.get('labels', [])
            agent_label_id = next((l['id'] for l in labels if l['name'] == LABEL_NAME), None)
            
            if not agent_label_id:
                label_body = {
                    "name": LABEL_NAME,
                    "labelListVisibility": "labelShow",
                    "messageListVisibility": "show"
                }
                created_label = self.service.users().labels().create(userId='me', body=label_body).execute()
                agent_label_id = created_label['id']

            # Query: newer than 7 days, without the Processed_By_Agent label
            query = f"newer_than:7d -label:{LABEL_NAME}"
            results = self.service.users().messages().list(userId='me', q=query).execute()
            messages = results.get('messages', [])
            
            # Fetch user email profile
            profile = self.service.users().getProfile(userId='me').execute()
            user_email = profile.get('emailAddress', '').lower()

            unprocessed = []
            for msg in messages:
                m_meta = self.service.users().messages().get(userId='me', id=msg['id'], format='full').execute()
                headers = m_meta['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), "No Subject")
                sender_raw = next((h['value'] for h in headers if h['name'].lower() == 'from'), "Unknown")
                
                # Extract clean email address
                match = re.search(r'<([^>]+)>', sender_raw)
                sender = match.group(1) if match else sender_raw
                
                # Skip self emails
                if user_email in sender.lower() or "TM-ex05" in subject:
                    continue

                snippet = m_meta.get('snippet', '')
                internal_date = int(m_meta.get('internalDate', 0))

                unprocessed.append({
                    'id': msg['id'],
                    'threadId': m_meta['threadId'],
                    'subject': subject,
                    'sender': sender,
                    'body': snippet,
                    'internalDate': internal_date,
                    'label_id_to_add': agent_label_id
                })
            
            # Sort chronologically (oldest first)
            unprocessed.sort(key=lambda x: x['internalDate'])
            return unprocessed
        except Exception as e:
            print(f"[Gmail Client] Error fetching emails: {e}")
            return []

    def send_reply(self, to_email, thread_id, subject, body_text):
        """Sends an email reply in HTML format (bilingual layout)."""
        try:
            message = EmailMessage()
            
            # Create standard HTML reply body
            html_content = f"""
            <div dir="rtl" style="font-family: Arial, sans-serif; text-align: right; line-height: 1.6;">
                {body_text.replace('\n', '<br>')}
            </div>
            """
            
            message.set_content(body_text) # Fallback plain text
            message.add_alternative(html_content, subtype='html')
            
            message['To'] = to_email
            # Standardizing reply subject
            if not subject.lower().startswith("re:"):
                message['Subject'] = f"Re: {subject}"
            else:
                message['Subject'] = subject
                
            message['In-Reply-To'] = thread_id
            message['References'] = thread_id

            encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
            body = {'raw': encoded_message, 'threadId': thread_id}
            
            self.service.users().messages().send(userId='me', body=body).execute()
            print(f"[Gmail Client] Reply sent successfully to {to_email}")
        except Exception as e:
            print(f"[Gmail Client] Error sending reply: {e}")

    def mark_as_processed(self, msg_id, label_id):
        try:
            self.service.users().messages().batchModify(
                userId='me',
                body={
                    'ids': [msg_id],
                    'removeLabelIds': ['UNREAD'],
                    'addLabelIds': [label_id]
                }
            ).execute()
            print(f"[Gmail Client] Marked message {msg_id} as processed.")
        except Exception as e:
            print(f"[Gmail Client] Error marking message: {e}")
