# 🎣 Phishing Simulation Dashboard

An interactive, educational phishing simulation dashboard built with **Streamlit** that provides hands-on cybersecurity training through realistic phishing attack scenarios. This tool integrates **BlackEye** phishing templates and **LocalXpose** tunneling to create a comprehensive learning environment for cybersecurity awareness.

## 🌟 Features

### 🕵️ **Three Role-Based Interfaces**
- **Attacker Dashboard**: Create and manage phishing campaigns
- **Victim Interface**: Experience realistic phishing attacks safely
- **Educational Dashboard**: Comprehensive cybersecurity learning content

### 🎯 **Comprehensive Phishing Simulation**
- **6 Professional Templates**: Google, Facebook, Microsoft 365, LinkedIn, Instagram, Twitter/X
- **4 Attack Vectors**: Email Phishing, SMS Phishing, Social Media, Clone Phishing
- **Real-time Tunneling**: LocalXpose integration for external access
- **Credential Capture**: Secure logging for educational analysis

### 📚 **Educational Content**
- **Email Phishing**: Traditional email-based attacks and protection strategies
- **SMS Phishing (Smishing)**: Mobile text message attacks
- **Spear Phishing**: Highly targeted, personalized attacks
- **Clone Phishing**: Perfect replicas of legitimate communications
- **Interactive Examples**: Real-world case studies and red flag identification

### 📊 **Analytics & Visualization**
- **Real-time Metrics**: Campaign success rates, click tracking, capture analytics
- **Interactive Charts**: Timeline analysis, attack vector effectiveness
- **Detailed Reporting**: Comprehensive data export and analysis

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Streamlit
- Required Python packages (see `requirements.txt`)

### Installation

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd phishing-simulation-dashboard
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   streamlit run app.py --server.port=8502 --server.address=0.0.0.0
   ```

4. **Access the Dashboard**
   Open your browser and navigate to: `http://localhost:8502`

## 📖 Usage Guide

### 🕵️ Attacker Interface

**Creating a Phishing Campaign:**
1. Select "Attacker" role in the sidebar
2. Fill in campaign details:
   - Campaign Name (e.g., "Educational Demo Campaign")
   - Target Email (e.g., "victim@example.com")
   - Select phishing template (Google, Facebook, etc.)
   - Choose attack vector (Email, SMS, Social Media, Clone)
3. Deploy the campaign:
   - Click "🚀 Start BlackEye Server" to launch the phishing template
   - Click "🌐 Create Tunnel" to generate a public URL
   - Click "📤 Generate Link" to create the phishing link

**Managing Campaigns:**
- View active campaigns in the dashboard
- Monitor click rates and success metrics
- Export campaign data for analysis

### 📱 Victim Interface

**Experiencing a Phishing Attack:**
1. Select "Victim" role in the sidebar
2. Browse the simulated inbox with realistic emails
3. Identify and click on suspicious phishing emails
4. Interact with the phishing form (credentials are safely captured)
5. Learn from the immediate educational reveal

**Learning Outcomes:**
- Understand how phishing attacks feel from victim perspective
- Practice identifying suspicious emails and links
- Experience the psychological tactics used by attackers

### 📚 Educational Dashboard

**Analytics Tab:**
- View comprehensive attack statistics
- Analyze timeline data and success rates
- Review captured data and metrics

**Educational Tabs:**
- **Email Phishing**: Learn about traditional email attacks
- **SMS Phishing**: Understand mobile text message threats
- **Clone Phishing**: Recognize perfect replicas of legitimate sites
- **Spear Phishing**: Study highly targeted, personalized attacks

## 🛠️ Architecture

### Core Components

1. **Main Application** (`app.py`)
   - Streamlit interface with role-based navigation
   - Session state management
   - Integration point for all components

2. **BlackEye Manager** (`blackeye_manager.py`)
   - Phishing template management
   - Local server orchestration
   - Template customization and deployment

3. **Tunnel Manager** (`tunnel_manager.py`)
   - LocalXpose integration
   - Public URL generation
   - Tunnel lifecycle management

4. **Data Manager** (`data_manager.py`)
   - Campaign storage and retrieval
   - Credential capture with secure hashing
   - Analytics data generation

5. **Educational Content** (`educational_content.py`)
   - Comprehensive phishing education materials
   - Interactive learning components
   - Real-world case studies and examples

### Data Storage

All data is stored locally in JSON files within the `/data` directory:
- `campaigns.json`: Campaign configurations and status
- `captured_credentials.json`: Securely hashed credential data
- `metrics.json`: Global analytics and performance data
- `victims.json`: Victim session tracking
- `clicks.json`: Click tracking and engagement metrics

## 🧪 Testing

### Automated Test Suite

Run the comprehensive test suite:
```bash
python test_application.py
```

**Test Coverage:**
- File structure validation
- Data persistence verification
- Component integration testing
- Backend functionality testing
- Educational content validation
- Server connectivity testing

### Manual Testing

1. **Interface Testing**: Verify all three role interfaces load correctly
2. **Campaign Flow**: Create, deploy, and monitor a complete campaign
3. **Victim Experience**: Test the full phishing simulation workflow
4. **Educational Content**: Navigate through all learning materials

## 🔒 Security & Ethics

### Security Measures
- **Password Hashing**: All captured passwords are SHA-256 hashed
- **Local Storage**: No data transmitted to external servers
- **Educational Disclaimers**: Clear notices on all phishing pages
- **Sandboxed Environment**: Isolated simulation environment

### Ethical Guidelines
- **Educational Purpose Only**: Tool designed exclusively for cybersecurity training
- **Informed Consent**: All participants must understand this is a simulation
- **No Real Attacks**: Never use for actual malicious phishing
- **Responsible Disclosure**: Report real vulnerabilities through proper channels

## 📊 Analytics & Reporting

### Available Metrics
- **Campaign Performance**: Success rates, click tracking, engagement metrics
- **Template Effectiveness**: Comparative analysis of different phishing templates
- **Timeline Analysis**: Attack patterns and victim response times
- **Educational Impact**: Learning progress and awareness improvements

### Data Export
Export comprehensive analytics data:
```python
from data_manager import DataManager
dm = DataManager()
export_file = dm.export_data(format="json")
```

## 🎓 Educational Outcomes

### Learning Objectives
- **Threat Recognition**: Identify common phishing tactics and red flags
- **Security Awareness**: Understand psychological manipulation techniques
- **Protective Measures**: Learn and implement cybersecurity best practices
- **Incident Response**: Know how to respond if targeted by real attacks

### Use Cases
- **Corporate Training**: Employee cybersecurity awareness programs
- **Educational Institutions**: Cybersecurity courses and workshops
- **Security Testing**: Baseline assessment of organizational awareness
- **Personal Education**: Individual cybersecurity skill development

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/new-feature`
3. Make your changes and add tests
4. Run the test suite: `python test_application.py`
5. Commit your changes: `git commit -am 'Add new feature'`
6. Push to the branch: `git push origin feature/new-feature`
7. Submit a Pull Request

### Adding New Templates
1. Add template HTML to `blackeye_manager.py`
2. Update template selection options in `app.py`
3. Add corresponding educational content
4. Test with the automated test suite

## 📝 Configuration

### Environment Variables
Create a `.env` file for custom configurations:
```env
STREAMLIT_SERVER_PORT=8502
BLACKEYE_SERVER_PORT=8080
LOCAL_DATA_PATH=/app/data
TUNNEL_PROVIDER=localxpose
```

### Customization Options
- **Templates**: Modify existing templates or add new ones
- **Educational Content**: Customize learning materials for specific audiences
- **Analytics**: Adjust metrics and reporting based on organizational needs
- **Branding**: Update interface styling and terminology

## 🐛 Troubleshooting

### Common Issues

**Port Conflicts:**
```bash
# Check if port is in use
lsof -i :8502
# Kill process if needed
pkill -f streamlit
```

**Missing Dependencies:**
```bash
# Reinstall requirements
pip install --upgrade -r requirements.txt
```

**Data Directory Issues:**
```bash
# Ensure data directory exists
mkdir -p /app/data
chmod 755 /app/data
```

### Support
- Check the test suite for component-specific issues
- Review the educational dashboard for usage guidance
- Examine log files in the application directory

## 📜 License

This project is developed for educational purposes. Please ensure compliance with local laws and institutional policies when using this tool for cybersecurity training.

## 🙏 Acknowledgments

- **BlackEye**: Phishing template framework
- **LocalXpose**: Secure tunneling solution
- **Streamlit**: Interactive web application framework
- **Plotly**: Data visualization and analytics
- **Cybersecurity Community**: Ongoing education and awareness efforts

## 📞 Support & Contact

For technical support, educational guidance, or contribution inquiries, please refer to the project documentation and community resources.

---

**⚠️ IMPORTANT DISCLAIMER**: This tool is designed exclusively for educational and awareness purposes. Any use for malicious activities is strictly prohibited and may violate local laws and regulations. Users are responsible for ensuring ethical and legal use of this simulation platform.