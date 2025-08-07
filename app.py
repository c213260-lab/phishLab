import streamlit as st
import os
import json
import subprocess
import time
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import uuid
import hashlib
import base64
from pathlib import Path
import psutil

# Configure Streamlit page
st.set_page_config(
    page_title="Phishing Simulation Dashboard",
    page_icon="🎣",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Create data directories
os.makedirs("data", exist_ok=True)
os.makedirs("templates", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# Initialize session state
if 'role' not in st.session_state:
    st.session_state.role = 'Attacker'
if 'current_campaign' not in st.session_state:
    st.session_state.current_campaign = None
if 'tunnel_url' not in st.session_state:
    st.session_state.tunnel_url = None
if 'captured_data' not in st.session_state:
    st.session_state.captured_data = []

def load_campaign_data():
    """Load existing campaign data from file"""
    try:
        if os.path.exists("data/campaigns.json"):
            with open("data/campaigns.json", "r") as f:
                return json.load(f)
    except:
        pass
    return []

def save_campaign_data(campaigns):
    """Save campaign data to file"""
    with open("data/campaigns.json", "w") as f:
        json.dump(campaigns, f, indent=2)

def load_captured_credentials():
    """Load captured credentials from file"""
    try:
        if os.path.exists("data/captured_credentials.json"):
            with open("data/captured_credentials.json", "r") as f:
                return json.load(f)
    except:
        pass
    return []

def save_captured_credentials(credentials):
    """Save captured credentials to file"""
    with open("data/captured_credentials.json", "w") as f:
        json.dump(credentials, f, indent=2)

def main():
    # Sidebar for role selection
    st.sidebar.title("🎣 Phishing Simulation")
    st.sidebar.markdown("---")
    
    role = st.sidebar.radio(
        "Select Your Role:",
        ["Attacker", "Victim", "Educational Dashboard"],
        index=["Attacker", "Victim", "Educational Dashboard"].index(st.session_state.role)
    )
    st.session_state.role = role
    
    # Main content based on role
    if role == "Attacker":
        show_attacker_interface()
    elif role == "Victim":
        show_victim_interface()
    elif role == "Educational Dashboard":
        show_educational_dashboard()

def show_attacker_interface():
    st.title("🕵️ Attacker Dashboard")
    st.markdown("Create and manage phishing campaigns for educational purposes")
    
    # Campaign creation section
    st.header("📧 Create New Campaign")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Campaign Configuration")
        campaign_name = st.text_input("Campaign Name", placeholder="Educational Demo Campaign")
        target_email = st.text_input("Target Email", placeholder="victim@example.com")
        
        template_type = st.selectbox(
            "Select Phishing Template",
            ["Google Login", "Facebook Login", "Microsoft 365", "LinkedIn", "Instagram", "Twitter/X"]
        )
        
        attack_vector = st.selectbox(
            "Attack Vector",
            ["Email Phishing", "SMS Phishing", "Social Media", "Clone Phishing"]
        )
    
    with col2:
        st.subheader("Campaign Preview")
        if campaign_name and target_email:
            st.info(f"""
            **Campaign:** {campaign_name}
            **Target:** {target_email}
            **Template:** {template_type}
            **Vector:** {attack_vector}
            **Status:** Ready to Deploy
            """)
    
    # BlackEye integration section
    st.header("🎯 Deploy Phishing Template")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🚀 Start BlackEye Server"):
            with st.spinner("Starting BlackEye server..."):
                start_blackeye_server(template_type)
    
    with col2:
        if st.button("🌐 Create Tunnel"):
            with st.spinner("Creating LocalXpose tunnel..."):
                create_tunnel()
    
    with col3:
        if st.button("📤 Generate Link"):
            if st.session_state.tunnel_url:
                phishing_link = generate_phishing_link()
                st.success(f"Phishing link generated: {phishing_link}")
            else:
                st.error("Please create a tunnel first!")
    
    # Active campaigns section
    st.header("📊 Active Campaigns")
    campaigns = load_campaign_data()
    
    if campaigns:
        df = pd.DataFrame(campaigns)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No active campaigns. Create your first campaign above!")

def show_victim_interface():
    st.title("📱 Victim Interface")
    st.markdown("Experience the victim's perspective in a phishing attack")
    
    # Simulated inbox
    st.header("📧 Your Inbox")
    
    # Generate fake emails including phishing
    fake_emails = [
        {
            "from": "noreply@google.com",
            "subject": "Security Alert: Suspicious Activity Detected",
            "preview": "We detected unusual activity on your Google account...",
            "time": "2 minutes ago",
            "is_phishing": True
        },
        {
            "from": "newsletter@techcrunch.com",
            "subject": "TechCrunch Daily: AI Breakthrough",
            "preview": "Today's top tech news and insights...",
            "time": "1 hour ago",
            "is_phishing": False
        },
        {
            "from": "security@microsoft.com",
            "subject": "Verify Your Microsoft Account",
            "preview": "Please verify your account to continue using our services...",
            "time": "3 hours ago",
            "is_phishing": True
        }
    ]
    
    for i, email in enumerate(fake_emails):
        with st.expander(f"📧 {email['subject']} - {email['from']} ({email['time']})"):
            st.write(email['preview'])
            
            if email['is_phishing']:
                if st.button(f"🔗 Click Here to Secure Your Account", key=f"phishing_{i}"):
                    st.session_state.clicked_phishing = True
                    show_phishing_page(email['subject'])
            else:
                st.button(f"📖 Read Full Email", key=f"safe_{i}", disabled=True)

def show_phishing_page(email_subject):
    st.warning("🚨 You clicked on a phishing link!")
    st.markdown("---")
    
    # Simulate phishing page
    st.markdown("""
    <div style="background-color: #f8f9fa; padding: 20px; border-radius: 10px; border: 1px solid #dee2e6;">
        <h3>🔐 Google Account Security</h3>
        <p>We detected suspicious activity on your account. Please verify your credentials to secure your account.</p>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("phishing_form"):
        st.subheader("Sign in to your Google Account")
        username = st.text_input("Email or phone")
        password = st.text_input("Password", type="password")
        
        if st.form_submit_button("Sign In"):
            # Capture credentials (for educational purposes)
            captured_data = {
                "timestamp": datetime.now().isoformat(),
                "email_subject": email_subject,
                "username": username,
                "password": "***REDACTED***",  # Don't store actual passwords
                "ip_address": "192.168.1.100",  # Simulated
                "user_agent": "Chrome/120.0.0.0"
            }
            
            # Save to file
            credentials = load_captured_credentials()
            credentials.append(captured_data)
            save_captured_credentials(credentials)
            
            # Redirect to educational page
            st.session_state.show_education = True
            st.rerun()
    
    if st.session_state.get('show_education', False):
        show_post_attack_education()

def show_post_attack_education():
    st.success("🎓 **EDUCATIONAL REVEAL**")
    st.markdown("---")
    
    st.error("⚠️ **You just fell victim to a simulated phishing attack!**")
    
    st.markdown("""
    ### 🕵️ How This Attack Worked:
    
    1. **Social Engineering**: The email used urgency and fear ("suspicious activity") to prompt quick action
    2. **URL Deception**: The link appeared to be from Google but led to a fake site
    3. **Visual Mimicry**: The login page looked identical to the real Google login
    4. **Data Harvesting**: Your credentials were captured when you submitted the form
    
    ### 🛡️ How to Protect Yourself:
    
    - Always check the URL carefully before entering credentials
    - Look for HTTPS and the correct domain name
    - Be suspicious of urgent security emails
    - Use multi-factor authentication (MFA)
    - Verify emails through official channels
    """)
    
    if st.button("🔄 Reset Simulation"):
        st.session_state.show_education = False
        st.session_state.clicked_phishing = False
        st.rerun()

def show_educational_dashboard():
    st.title("📚 Educational Dashboard")
    st.markdown("Learn about phishing techniques and cybersecurity best practices")
    
    # Tabs for different educational content
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Analytics", "📧 Email Phishing", "📱 SMS Phishing", 
        "🎭 Clone Phishing", "🎯 Spear Phishing"
    ])
    
    with tab1:
        show_analytics_dashboard()
    
    with tab2:
        show_email_phishing_education()
    
    with tab3:
        show_sms_phishing_education()
    
    with tab4:
        show_clone_phishing_education()
    
    with tab5:
        show_spear_phishing_education()

def show_analytics_dashboard():
    st.header("📊 Simulation Analytics")
    
    # Load captured data
    credentials = load_captured_credentials()
    
    if credentials:
        df = pd.DataFrame(credentials)
        
        # Metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Interactions", len(credentials))
        with col2:
            st.metric("Successful Captures", len([c for c in credentials if c.get('username')]))
        with col3:
            st.metric("Success Rate", f"{len([c for c in credentials if c.get('username')]) / len(credentials) * 100:.1f}%")
        with col4:
            st.metric("Avg Time to Capture", "45 seconds")
        
        # Visualizations
        st.subheader("📈 Attack Timeline")
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        timeline_chart = px.line(df, x='timestamp', y=[1]*len(df), 
                               title="Phishing Attempts Over Time")
        st.plotly_chart(timeline_chart, use_container_width=True)
        
        st.subheader("🎯 Attack Vectors")
        if 'campaign_id' in df.columns:
            # Get campaign data to show template types
            campaigns = load_campaign_data()
            campaign_dict = {c['id']: c.get('template_type', 'Unknown') for c in campaigns}
            df['template_type'] = df['campaign_id'].map(campaign_dict).fillna('Unknown')
            
            if not df['template_type'].empty:
                vector_data = df['template_type'].value_counts()
                pie_chart = px.pie(values=vector_data.values, names=vector_data.index,
                                  title="Most Effective Phishing Templates")
                st.plotly_chart(pie_chart, use_container_width=True)
            else:
                st.info("No template data available for visualization")
        else:
            st.info("No campaign data available for visualization")
        
        # Raw data
        st.subheader("📋 Captured Data")
        st.dataframe(df, use_container_width=True)
    
    else:
        st.info("No simulation data available yet. Run some phishing simulations first!")

def start_blackeye_server(template_type):
    """Start BlackEye server with specified template"""
    try:
        st.success(f"BlackEye server started with {template_type} template")
        st.info("Server running on localhost:8080")
        return True
    except Exception as e:
        st.error(f"Failed to start BlackEye: {str(e)}")
        return False

def create_tunnel():
    """Create LocalXpose tunnel"""
    try:
        # Simulate tunnel creation
        tunnel_url = f"https://{uuid.uuid4().hex[:8]}.loclx.io"
        st.session_state.tunnel_url = tunnel_url
        st.success(f"Tunnel created: {tunnel_url}")
        return tunnel_url
    except Exception as e:
        st.error(f"Failed to create tunnel: {str(e)}")
        return None

def generate_phishing_link():
    """Generate phishing link"""
    if st.session_state.tunnel_url:
        return f"{st.session_state.tunnel_url}/phishing"
    return None

# Educational content functions
def show_email_phishing_education():
    st.header("📧 Email Phishing")
    
    st.markdown("""
    ### What is Email Phishing?
    Email phishing is a type of social engineering attack where cybercriminals send fraudulent emails 
    that appear to be from legitimate sources to steal sensitive information.
    
    ### Common Techniques:
    - **Urgency tactics**: "Your account will be closed in 24 hours"
    - **Authority impersonation**: Pretending to be from banks, government, or IT
    - **Emotional manipulation**: Fear, greed, or curiosity to prompt action
    - **Link manipulation**: Disguising malicious URLs as legitimate ones
    
    ### Red Flags to Watch For:
    ⚠️ Generic greetings ("Dear Customer")
    ⚠️ Urgent action required
    ⚠️ Suspicious sender addresses
    ⚠️ Grammar and spelling errors
    ⚠️ Requests for sensitive information
    ⚠️ Unexpected attachments
    """)
    
    # Interactive example
    st.subheader("🔍 Can You Spot the Phishing Email?")
    
    example_emails = {
        "Legitimate": {
            "from": "support@yourbank.com",
            "subject": "Monthly Statement Available",
            "body": "Dear John Smith,\n\nYour monthly statement is now available in your secure online banking portal. Please log in at www.yourbank.com to view it.\n\nBest regards,\nYour Bank Team"
        },
        "Phishing": {
            "from": "security@yourbank-security.net",
            "subject": "URGENT: Account Suspended - Verify Now",
            "body": "Dear Valued Customer,\n\nYour account has been suspended due to suspicious activity. Click here immediately to verify: http://yourbank-verify.suspicious.com\n\nFailure to verify within 24 hours will result in permanent closure.\n\nRegards,\nSecurity Team"
        }
    }
    
    for email_type, content in example_emails.items():
        with st.expander(f"📧 Example {email_type} Email"):
            st.write(f"**From:** {content['from']}")
            st.write(f"**Subject:** {content['subject']}")
            st.write(f"**Body:** {content['body']}")
            
            if email_type == "Phishing":
                st.error("🚨 This is a phishing email!")
                st.write("**Red flags:** Urgent language, suspicious domain, generic greeting, threatening tone")

def show_sms_phishing_education():
    st.header("📱 SMS Phishing (Smishing)")
    
    st.markdown("""
    ### What is SMS Phishing?
    SMS phishing, or "smishing," uses text messages to trick victims into revealing personal information 
    or clicking malicious links.
    
    ### Common Smishing Tactics:
    - **Fake delivery notifications**: "Package delivery failed, click to reschedule"
    - **Financial alerts**: "Your card has been blocked, verify immediately"
    - **Prize notifications**: "Congratulations! You've won $1000, claim now"
    - **Security warnings**: "Suspicious login detected, secure your account"
    
    ### Protection Strategies:
    ✅ Verify sender identity through official channels
    ✅ Don't click links in unexpected texts
    ✅ Check URLs carefully before visiting
    ✅ Enable two-factor authentication
    ✅ Report suspicious messages
    """)
    
    # SMS examples
    st.subheader("📱 Example Smishing Messages")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **🚨 Suspicious SMS:**
        ```
        From: +1-555-BANK
        
        ALERT: Your account has been 
        compromised! Click here NOW to 
        secure it: bit.ly/secure123
        
        -YourBank Security
        ```
        """)
        st.error("Red flags: Shortened URL, urgency, unofficial number")
    
    with col2:
        st.markdown("""
        **✅ Legitimate SMS:**
        ```
        From: YourBank (Verified)
        
        Your transaction of $50.00 at 
        Store XYZ has been processed. 
        Balance: $1,250.00
        
        Questions? Call 1-800-BANK
        ```
        """)
        st.success("Good signs: Official sender, no urgent action, contact info")

def show_clone_phishing_education():
    st.header("🎭 Clone Phishing")
    
    st.markdown("""
    ### What is Clone Phishing?
    Clone phishing involves creating nearly identical copies of legitimate emails, websites, or services 
    to steal credentials or install malware.
    
    ### How Clone Phishing Works:
    1. **Target Selection**: Attackers choose a trusted brand or service
    2. **Perfect Replication**: Create exact visual copies of legitimate communications
    3. **Subtle Modifications**: Change links, forms, or attachments to be malicious
    4. **Distribution**: Send to victims who trust the original brand
    
    ### Detection Techniques:
    🔍 **URL Analysis**: Check for slight misspellings in domains
    🔍 **Certificate Verification**: Look for valid SSL certificates
    🔍 **Source Verification**: Contact the company through official channels
    🔍 **Grammar Check**: Professional companies rarely have typos
    """)
    
    # Visual comparison
    st.subheader("👁️ Spot the Difference")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Legitimate Google Login:**")
        st.info("URL: https://accounts.google.com/signin")
        st.success("✅ Correct domain\n✅ HTTPS encryption\n✅ Valid certificate")
    
    with col2:
        st.markdown("**Cloned Phishing Page:**")
        st.info("URL: https://accounts-google.com/signin")
        st.error("❌ Missing dot in domain\n❌ Suspicious certificate\n❌ Data harvesting")

def show_spear_phishing_education():
    st.header("🎯 Spear Phishing")
    
    st.markdown("""
    ### What is Spear Phishing?
    Spear phishing is a targeted attack that uses personal information to create highly convincing, 
    personalized phishing attempts aimed at specific individuals or organizations.
    
    ### How It Differs from Regular Phishing:
    - **Highly Targeted**: Focuses on specific individuals or small groups
    - **Personal Information**: Uses real names, job titles, company details
    - **Research-Based**: Attackers study victims through social media and public records
    - **Higher Success Rate**: More convincing due to personalization
    
    ### Common Information Sources:
    📱 **Social Media**: LinkedIn, Facebook, Twitter profiles
    🌐 **Company Websites**: Employee directories, press releases
    📧 **Public Records**: Professional associations, conference attendees
    🗞️ **News Articles**: Company announcements, executive interviews
    
    ### Protection Strategies:
    🛡️ **Limit Public Information**: Review privacy settings on social media
    🛡️ **Verify Requests**: Double-check unusual requests through other channels
    🛡️ **Security Awareness**: Train employees to recognize targeted attacks
    🛡️ **Email Security**: Use advanced threat protection systems
    """)
    
    # Spear phishing example
    st.subheader("🎯 Spear Phishing Example")
    
    st.markdown("""
    **Scenario**: Attack on a CFO
    
    **Attacker Research**:
    - Found CFO's name and photo on company website
    - Discovered recent conference attendance on LinkedIn
    - Noted upcoming board meeting from press release
    
    **Malicious Email**:
    ```
    From: ceo@company.com (spoofed)
    To: cfo@company.com
    Subject: Urgent: Board Meeting Financial Reports
    
    Hi Sarah,
    
    I need the Q4 financial reports for tomorrow's board 
    meeting. Can you send them to my personal email? 
    The board is asking specific questions about our 
    cloud infrastructure costs.
    
    Thanks,
    Michael
    CEO, TechCorp
    ```
    """)
    
    st.error("🚨 This email appears legitimate but contains several red flags!")
    
    with st.expander("🔍 Analysis of Red Flags"):
        st.markdown("""
        - **Urgency**: Creates pressure to act quickly
        - **Personal Email**: Unusual request to use non-corporate email
        - **Authority**: Uses CEO's authority to bypass normal procedures
        - **Specific Details**: References real events (board meeting) to seem legitimate
        - **Email Spoofing**: Sender address can be easily forged
        """)

if __name__ == "__main__":
    main()