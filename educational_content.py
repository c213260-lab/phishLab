import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, timedelta

class EducationalContent:
    def __init__(self):
        self.phishing_types = {
            "email_phishing": {
                "title": "📧 Email Phishing",
                "description": "Traditional email-based attacks targeting credentials and sensitive information",
                "techniques": [
                    "Urgent action required messages",
                    "Authority impersonation (banks, government, IT)",
                    "Emotional manipulation (fear, greed, curiosity)",
                    "Link manipulation and URL deception",
                    "Attachment-based malware delivery"
                ]
            },
            "sms_phishing": {
                "title": "📱 SMS Phishing (Smishing)",
                "description": "Text message-based attacks exploiting mobile communication channels",
                "techniques": [
                    "Fake delivery notifications",
                    "Financial account alerts",
                    "Prize and lottery notifications",
                    "Two-factor authentication bypass",
                    "Shortened URL obfuscation"
                ]
            },
            "spear_phishing": {
                "title": "🎯 Spear Phishing",
                "description": "Highly targeted attacks using personal information and social engineering",
                "techniques": [
                    "Personal information research",
                    "Social media reconnaissance",
                    "Business email compromise (BEC)",
                    "Executive impersonation",
                    "Industry-specific targeting"
                ]
            },
            "clone_phishing": {
                "title": "🎭 Clone Phishing",
                "description": "Creating identical copies of legitimate communications with malicious modifications",
                "techniques": [
                    "Email template replication",
                    "Website interface cloning",
                    "Brand impersonation",
                    "SSL certificate spoofing",
                    "Domain name similarity attacks"
                ]
            }
        }
    
    def show_phishing_awareness_content(self):
        """Display comprehensive phishing awareness content"""
        st.header("🛡️ Phishing Awareness & Protection")
        
        # Overview section
        st.subheader("Understanding Phishing Attacks")
        st.markdown("""
        Phishing is a form of social engineering where attackers deceive individuals into revealing 
        sensitive information such as usernames, passwords, and credit card details by impersonating 
        a trustworthy entity in digital communications.
        
        **Key Statistics:**
        - 90% of data breaches start with phishing emails
        - Phishing attempts have increased 65% in the last year
        - Average cost of a successful phishing attack: $4.91 million
        - 1 in 99 emails is a phishing attack
        """)
        
        # Interactive phishing type selector
        st.subheader("🎯 Types of Phishing Attacks")
        
        selected_type = st.selectbox(
            "Select a phishing type to learn more:",
            options=list(self.phishing_types.keys()),
            format_func=lambda x: self.phishing_types[x]["title"]
        )
        
        self._show_phishing_type_details(selected_type)
    
    def _show_phishing_type_details(self, phishing_type):
        """Show details for a specific phishing type"""
        if phishing_type not in self.phishing_types:
            return
        
        details = self.phishing_types[phishing_type]
        
        st.markdown(f"### {details['title']}")
        st.markdown(details['description'])
        
        st.markdown("**Common Techniques:**")
        for technique in details['techniques']:
            st.markdown(f"• {technique}")
        
        # Show specific content based on type
        if phishing_type == "email_phishing":
            self._show_email_phishing_details()
        elif phishing_type == "sms_phishing":
            self._show_sms_phishing_details()
        elif phishing_type == "spear_phishing":
            self._show_spear_phishing_details()
        elif phishing_type == "clone_phishing":
            self._show_clone_phishing_details()
    
    def _show_email_phishing_details(self):
        """Detailed content for email phishing"""
        st.markdown("---")
        st.subheader("🔍 Email Phishing Deep Dive")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Red Flags to Watch For:**")
            red_flags = [
                "Generic greetings ('Dear Customer')",
                "Urgent action required language",
                "Suspicious sender addresses",
                "Grammar and spelling errors",
                "Requests for sensitive information",
                "Unexpected attachments",
                "Mismatched URLs when hovering over links",
                "Poor quality logos or graphics"
            ]
            
            for flag in red_flags:
                st.markdown(f"🚩 {flag}")
        
        with col2:
            st.markdown("**Protection Strategies:**")
            protections = [
                "Verify sender through independent channels",
                "Check URLs before clicking",
                "Use multi-factor authentication",
                "Keep software updated",
                "Use email filtering solutions",
                "Report suspicious emails",
                "Regular security awareness training",
                "Backup important data regularly"
            ]
            
            for protection in protections:
                st.markdown(f"✅ {protection}")
        
        # Interactive email analysis
        st.markdown("### 📧 Interactive Email Analysis")
        
        with st.expander("🔍 Analyze This Email - Is it Phishing?"):
            sample_email = """
            From: security-team@microsft-support.com
            Subject: URGENT: Your Microsoft Account Will Be Suspended
            
            Dear Valued Customer,
            
            We have detected suspicious activity on your Microsoft account. Your account 
            will be suspended within 24 hours unless you verify your identity immediately.
            
            Click here to verify your account: http://verify-microsoft.security-check.net
            
            Failure to verify will result in permanent account closure and data loss.
            
            Best regards,
            Microsoft Security Team
            """
            
            st.code(sample_email)
            
            if st.button("🔍 Show Analysis"):
                st.error("🚨 This is a PHISHING EMAIL!")
                st.markdown("""
                **Identified Red Flags:**
                - Misspelled domain: 'microsft-support.com' (missing 'o')
                - Urgent language: 'URGENT', '24 hours', 'immediately'
                - Generic greeting: 'Dear Valued Customer'
                - Suspicious URL: Not official Microsoft domain
                - Threatening tone: 'permanent account closure'
                - Grammar issues: Awkward phrasing throughout
                """)
    
    def _show_sms_phishing_details(self):
        """Detailed content for SMS phishing"""
        st.markdown("---")
        st.subheader("📱 SMS Phishing (Smishing) Deep Dive")
        
        # Common smishing scenarios
        scenarios = {
            "Package Delivery": {
                "message": "FedEx: Your package delivery failed. Reschedule at: bit.ly/fedex-delivery",
                "analysis": "Uses urgency and convenience to trick users into clicking malicious links"
            },
            "Banking Alert": {
                "message": "ALERT: Unusual activity detected on your account. Verify immediately: secure-bank.net",
                "analysis": "Creates fear about financial security to prompt immediate action"
            },
            "Prize Notification": {
                "message": "Congratulations! You've won $1000! Claim your prize: winner-claim.com/prize123",
                "analysis": "Exploits greed and excitement to bypass critical thinking"
            },
            "Tax Refund": {
                "message": "IRS: You're eligible for a $850 tax refund. Claim now: irs-refund-portal.org",
                "analysis": "Impersonates government agency and offers financial incentive"
            }
        }
        
        selected_scenario = st.selectbox(
            "Select a smishing scenario to analyze:",
            list(scenarios.keys())
        )
        
        scenario = scenarios[selected_scenario]
        
        st.markdown("**Sample Message:**")
        st.info(scenario["message"])
        
        st.markdown("**Analysis:**")
        st.warning(scenario["analysis"])
        
        # Protection tips specific to SMS
        st.markdown("### 🛡️ SMS-Specific Protection Tips")
        sms_tips = [
            "Never click links in unsolicited text messages",
            "Verify sender identity through official channels",
            "Be suspicious of urgent financial messages",
            "Check for poor grammar and spelling",
            "Don't provide personal information via text",
            "Enable SMS filtering on your device",
            "Report suspicious texts to your carrier (forward to 7726/SPAM)"
        ]
        
        for tip in sms_tips:
            st.markdown(f"• {tip}")
    
    def _show_spear_phishing_details(self):
        """Detailed content for spear phishing"""
        st.markdown("---")
        st.subheader("🎯 Spear Phishing Deep Dive")
        
        # Explain the targeting process
        st.markdown("### 🔍 How Attackers Research Targets")
        
        research_sources = {
            "Social Media": [
                "LinkedIn profiles reveal job titles and responsibilities",
                "Facebook posts show personal interests and relationships",
                "Twitter interactions reveal communication patterns",
                "Instagram stories show daily routines and locations"
            ],
            "Company Information": [
                "Corporate websites list employee directories",
                "Press releases announce executive changes",
                "Conference attendee lists show industry involvement",
                "Professional association memberships"
            ],
            "Public Records": [
                "Property ownership records",
                "Business registration documents",
                "Professional licenses and certifications",
                "Court records and legal documents"
            ]
        }
        
        for source, details in research_sources.items():
            with st.expander(f"📊 {source}"):
                for detail in details:
                    st.markdown(f"• {detail}")
        
        # Spear phishing scenario
        st.markdown("### 🎭 Realistic Spear Phishing Scenario")
        
        with st.expander("📧 CEO Fraud Attack Simulation"):
            st.markdown("""
            **Target:** Sarah Johnson, CFO at TechCorp
            **Attacker Research:**
            - LinkedIn: Recently promoted to CFO, previously at Goldman Sachs
            - Company website: Photo and bio on leadership page
            - Press release: Company acquiring startup, board meeting next week
            - Twitter: Recently tweeted about cybersecurity conference
            
            **Malicious Email:**
            ```
            From: michael.brown@techcorp.com (CEO - spoofed email)
            To: sarah.johnson@techcorp.com
            Subject: Urgent: Acquisition Payment Authorization Needed
            
            Hi Sarah,
            
            Hope the cybersecurity conference was valuable. I need your immediate 
            assistance with the CloudTech acquisition we discussed in the board 
            meeting. 
            
            The sellers are requesting urgent wire transfer authorization for the 
            escrow account. Can you process a $2.5M transfer to the account details 
            I'm sending separately?
            
            This needs to be completed today as their board meets tomorrow and 
            any delays could kill the deal.
            
            Thanks for handling this quickly.
            
            Best,
            Michael
            
            Sent from my iPhone
            ```
            """)
            
            st.error("🚨 This is a sophisticated spear phishing attack!")
            
            st.markdown("""
            **Why This Attack is Dangerous:**
            - Uses real names and recent events
            - References legitimate business activities
            - Creates urgency with business justification
            - Email appears to come from CEO (spoofed)
            - Mentions specific dollar amount for credibility
            - Uses casual tone consistent with internal communication
            """)
    
    def _show_clone_phishing_details(self):
        """Detailed content for clone phishing"""
        st.markdown("---")
        st.subheader("🎭 Clone Phishing Deep Dive")
        
        st.markdown("""
        Clone phishing involves creating nearly identical replicas of legitimate communications,
        making them extremely difficult to detect without careful examination.
        """)
        
        # Visual comparison tool
        st.markdown("### 👁️ Spot the Difference Challenge")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**🟢 Legitimate Google Login**")
            st.markdown("""
            ```
            URL: https://accounts.google.com
            Certificate: ✅ Valid Google SSL
            Domain: google.com
            HTTPS: ✅ Secure connection
            ```
            """)
            st.success("This is the real Google login page")
        
        with col2:
            st.markdown("**🔴 Cloned Phishing Page**")
            st.markdown("""
            ```
            URL: https://accounts-google.com
            Certificate: ❌ Invalid/Self-signed
            Domain: accounts-google.com
            HTTPS: ⚠️ May appear secure but isn't
            ```
            """)
            st.error("This is a malicious clone")
        
        # Detection techniques
        st.markdown("### 🔍 Clone Detection Techniques")
        
        detection_methods = [
            {
                "method": "URL Verification",
                "description": "Check the exact domain name for subtle misspellings",
                "example": "google.com vs googIe.com (capital i instead of lowercase L)"
            },
            {
                "method": "SSL Certificate Check",
                "description": "Verify the SSL certificate is issued to the correct organization",
                "example": "Click the padlock icon to view certificate details"
            },
            {
                "method": "Source Code Analysis",
                "description": "Examine page source for suspicious external links or scripts",
                "example": "Right-click → View Source to check for malicious code"
            },
            {
                "method": "Behavior Observation",
                "description": "Notice if the page behaves differently than expected",
                "example": "Unusual redirects, error messages, or loading speeds"
            }
        ]
        
        for method in detection_methods:
            with st.expander(f"🔍 {method['method']}"):
                st.markdown(f"**Description:** {method['description']}")
                st.markdown(f"**Example:** {method['example']}")
    
    def show_cybersecurity_best_practices(self):
        """Display comprehensive cybersecurity best practices"""
        st.header("🛡️ Cybersecurity Best Practices")
        
        practices = {
            "🔐 Password Security": [
                "Use unique passwords for each account",
                "Enable multi-factor authentication (MFA)",
                "Use a password manager",
                "Create passwords with at least 12 characters",
                "Include mix of uppercase, lowercase, numbers, and symbols",
                "Avoid personal information in passwords",
                "Change passwords if account is compromised"
            ],
            "📧 Email Security": [
                "Verify sender identity before responding",
                "Don't click suspicious links or attachments",
                "Use email encryption for sensitive information",
                "Enable spam filtering",
                "Report phishing attempts",
                "Be cautious with public Wi-Fi email access",
                "Regularly review email forwarding rules"
            ],
            "🌐 Web Browsing Safety": [
                "Keep browsers updated",
                "Use HTTPS websites when possible",
                "Be careful with downloads",
                "Use reputable antivirus software",
                "Avoid suspicious pop-ups",
                "Clear cookies and cache regularly",
                "Use privacy-focused browsers"
            ],
            "📱 Mobile Security": [
                "Keep apps and OS updated",
                "Only download apps from official stores",
                "Review app permissions",
                "Use device lock screens",
                "Enable remote wipe capabilities",
                "Be cautious on public Wi-Fi",
                "Regularly backup important data"
            ],
            "🏢 Workplace Security": [
                "Follow company security policies",
                "Secure physical workspace",
                "Use VPN for remote work",
                "Report security incidents immediately",
                "Attend security training sessions",
                "Lock computers when away",
                "Be careful with sensitive documents"
            ]
        }
        
        selected_category = st.selectbox(
            "Select a security category:",
            list(practices.keys())
        )
        
        st.markdown(f"### {selected_category}")
        
        for practice in practices[selected_category]:
            st.markdown(f"✅ {practice}")
        
        # Interactive security assessment
        st.markdown("---")
        st.subheader("🔍 Personal Security Assessment")
        
        with st.expander("Take the Security Quiz"):
            self._show_security_quiz()
    
    def _show_security_quiz(self):
        """Interactive security assessment quiz"""
        questions = [
            {
                "question": "How often should you change your passwords?",
                "options": ["Monthly", "Only when compromised", "Every 6 months", "Annually"],
                "correct": 1,
                "explanation": "Passwords should be changed when compromised, not on a regular schedule."
            },
            {
                "question": "What's the most important security feature to enable on your accounts?",
                "options": ["Strong password", "Multi-factor authentication", "Email notifications", "Password recovery"],
                "correct": 1,
                "explanation": "MFA significantly increases account security even if passwords are compromised."
            },
            {
                "question": "What should you do if you receive a suspicious email?",
                "options": ["Delete it immediately", "Forward to IT/Security team", "Reply asking for verification", "Click to investigate"],
                "correct": 1,
                "explanation": "Forwarding to your security team helps protect others and improves defenses."
            },
            {
                "question": "Which is the safest way to access your bank account?",
                "options": ["Email link", "Google search", "Type URL directly", "Social media link"],
                "correct": 2,
                "explanation": "Typing the URL directly ensures you reach the legitimate website."
            }
        ]
        
        score = 0
        for i, q in enumerate(questions):
            st.markdown(f"**Question {i+1}:** {q['question']}")
            answer = st.radio(f"Select your answer:", q['options'], key=f"q{i}")
            
            if st.button(f"Check Answer", key=f"check{i}"):
                if q['options'].index(answer) == q['correct']:
                    st.success("✅ Correct!")
                    score += 1
                else:
                    st.error(f"❌ Incorrect. {q['explanation']}")
                
                st.info(f"**Explanation:** {q['explanation']}")
            
            st.markdown("---")
    
    def show_incident_response_guide(self):
        """Display incident response guidance"""
        st.header("🚨 What to Do If You've Been Phished")
        
        response_steps = [
            {
                "step": "1. Don't Panic",
                "actions": [
                    "Stay calm and assess the situation",
                    "Document what happened",
                    "Note the time and details of the incident"
                ]
            },
            {
                "step": "2. Secure Your Accounts",
                "actions": [
                    "Change passwords immediately",
                    "Enable multi-factor authentication",
                    "Check for unauthorized transactions",
                    "Review account settings and permissions"
                ]
            },
            {
                "step": "3. Scan for Malware",
                "actions": [
                    "Run a full antivirus scan",
                    "Check for unusual browser extensions",
                    "Look for unfamiliar programs",
                    "Update all software and systems"
                ]
            },
            {
                "step": "4. Report the Incident",
                "actions": [
                    "Contact your IT department (if applicable)",
                    "Report to relevant authorities (FBI IC3, FTC)",
                    "Notify your bank if financial information was compromised",
                    "Report to the impersonated organization"
                ]
            },
            {
                "step": "5. Monitor and Follow Up",
                "actions": [
                    "Monitor accounts for suspicious activity",
                    "Check credit reports",
                    "Set up fraud alerts",
                    "Keep records of all communications"
                ]
            }
        ]
        
        for step_info in response_steps:
            with st.expander(f"📋 {step_info['step']}"):
                for action in step_info['actions']:
                    st.markdown(f"• {action}")
        
        # Emergency contact information
        st.markdown("---")
        st.subheader("📞 Emergency Contacts")
        
        contacts = {
            "🏛️ Government Agencies": [
                "FBI Internet Crime Complaint Center (IC3): ic3.gov",
                "Federal Trade Commission (FTC): reportfraud.ftc.gov",
                "IRS (for tax scams): irs.gov/privacy-disclosure/report-phishing",
                "Local law enforcement for serious threats"
            ],
            "🏦 Financial Institutions": [
                "Contact your bank's fraud department",
                "Credit card company fraud lines",
                "Credit bureaus (Experian, Equifax, TransUnion)",
                "Consider placing fraud alerts on your credit"
            ],
            "💻 Technology Support": [
                "Your company's IT security team",
                "Email provider's abuse team",
                "Antivirus software support",
                "Cloud service provider security teams"
            ]
        }
        
        for category, contact_list in contacts.items():
            with st.expander(category):
                for contact in contact_list:
                    st.markdown(f"• {contact}")
    
    def create_awareness_visualization(self, data):
        """Create visualizations for phishing awareness"""
        if not data:
            return None
        
        # Timeline of attacks
        fig_timeline = go.Figure()
        
        dates = [item['date'] for item in data.get('timeline_data', [])]
        clicks = [item['clicks'] for item in data.get('timeline_data', [])]
        captures = [item['captures'] for item in data.get('timeline_data', [])]
        
        fig_timeline.add_trace(go.Scatter(
            x=dates, y=clicks, mode='lines+markers',
            name='Clicks', line=dict(color='orange')
        ))
        
        fig_timeline.add_trace(go.Scatter(
            x=dates, y=captures, mode='lines+markers',
            name='Captures', line=dict(color='red')
        ))
        
        fig_timeline.update_layout(
            title='Phishing Attack Timeline',
            xaxis_title='Date',
            yaxis_title='Count',
            hovermode='x unified'
        )
        
        return fig_timeline
    
    def show_real_world_examples(self):
        """Display real-world phishing examples and case studies"""
        st.header("🌍 Real-World Phishing Case Studies")
        
        case_studies = {
            "Target Data Breach (2013)": {
                "description": "Attackers used phishing emails to gain access to Target's network, ultimately compromising 40 million credit card accounts.",
                "attack_vector": "Spear phishing email to HVAC vendor",
                "impact": "40 million credit cards, $292 million in costs",
                "lessons": [
                    "Third-party vendors can be weak links",
                    "Network segmentation is crucial",
                    "Monitor for unusual network activity",
                    "Vendor security assessments are essential"
                ]
            },
            "Google/Facebook Wire Fraud (2013-2015)": {
                "description": "Lithuanian scammer sent fake invoices impersonating Quanta Computer, stealing over $100 million from Google and Facebook.",
                "attack_vector": "Business Email Compromise (BEC)",
                "impact": "$100+ million stolen",
                "lessons": [
                    "Verify payment requests through multiple channels",
                    "Implement financial approval processes",
                    "Train finance teams on social engineering",
                    "Use digital signatures for financial documents"
                ]
            },
            "Twitter Bitcoin Scam (2020)": {
                "description": "Attackers used social engineering to compromise Twitter employee accounts, then posted bitcoin scams from high-profile accounts.",
                "attack_vector": "Voice phishing (vishing) targeting employees",
                "impact": "130 accounts compromised, $118,000 in bitcoin stolen",
                "lessons": [
                    "Employee training on phone-based social engineering",
                    "Implement privileged access management",
                    "Use multi-factor authentication for admin access",
                    "Monitor for unusual account activity"
                ]
            }
        }
        
        selected_case = st.selectbox(
            "Select a case study:",
            list(case_studies.keys())
        )
        
        case = case_studies[selected_case]
        
        st.markdown(f"### {selected_case}")
        st.markdown(f"**Description:** {case['description']}")
        st.markdown(f"**Attack Vector:** {case['attack_vector']}")
        st.markdown(f"**Impact:** {case['impact']}")
        
        st.markdown("**Key Lessons Learned:**")
        for lesson in case['lessons']:
            st.markdown(f"• {lesson}")
        
        st.markdown("---")
        st.info("""
        💡 **Key Takeaway**: Even major technology companies with sophisticated security teams 
        can fall victim to well-crafted phishing attacks. The human element remains the weakest 
        link in cybersecurity, making education and awareness crucial for everyone.
        """)