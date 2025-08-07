import json
import os
import uuid
from datetime import datetime, timedelta
import hashlib

class DataManager:
    def __init__(self):
        self.data_dir = "data"
        self.campaigns_file = os.path.join(self.data_dir, "campaigns.json")
        self.credentials_file = os.path.join(self.data_dir, "captured_credentials.json")
        self.metrics_file = os.path.join(self.data_dir, "metrics.json")
        self.victims_file = os.path.join(self.data_dir, "victims.json")
        
        # Ensure data directory exists
        os.makedirs(self.data_dir, exist_ok=True)
        
        # Initialize files if they don't exist
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize data files if they don't exist"""
        files_to_init = [
            (self.campaigns_file, []),
            (self.credentials_file, []),
            (self.metrics_file, {"total_campaigns": 0, "total_clicks": 0, "total_captures": 0}),
            (self.victims_file, [])
        ]
        
        for file_path, default_data in files_to_init:
            if not os.path.exists(file_path):
                with open(file_path, 'w') as f:
                    json.dump(default_data, f, indent=2)
    
    def create_campaign(self, name, target_email, template_type, attack_vector):
        """Create a new phishing campaign"""
        campaign = {
            "id": str(uuid.uuid4()),
            "name": name,
            "target_email": target_email,
            "template_type": template_type,
            "attack_vector": attack_vector,
            "created_at": datetime.now().isoformat(),
            "status": "created",
            "clicks": 0,
            "captures": 0,
            "tunnel_url": None,
            "phishing_link": None
        }
        
        campaigns = self.load_campaigns()
        campaigns.append(campaign)
        self.save_campaigns(campaigns)
        
        return campaign
    
    def load_campaigns(self):
        """Load all campaigns from file"""
        try:
            with open(self.campaigns_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def save_campaigns(self, campaigns):
        """Save campaigns to file"""
        with open(self.campaigns_file, 'w') as f:
            json.dump(campaigns, f, indent=2)
    
    def update_campaign(self, campaign_id, updates):
        """Update a specific campaign"""
        campaigns = self.load_campaigns()
        for campaign in campaigns:
            if campaign["id"] == campaign_id:
                campaign.update(updates)
                break
        self.save_campaigns(campaigns)
    
    def get_campaign(self, campaign_id):
        """Get a specific campaign by ID"""
        campaigns = self.load_campaigns()
        for campaign in campaigns:
            if campaign["id"] == campaign_id:
                return campaign
        return None
    
    def capture_credential(self, username, password, campaign_id=None, additional_data=None):
        """Capture and store credential data"""
        capture = {
            "id": str(uuid.uuid4()),
            "timestamp": datetime.now().isoformat(),
            "username": username,
            "password_hash": hashlib.sha256(password.encode()).hexdigest() if password else None,
            "campaign_id": campaign_id,
            "ip_address": additional_data.get("ip_address", "Unknown") if additional_data else "Unknown",
            "user_agent": additional_data.get("user_agent", "Unknown") if additional_data else "Unknown",
            "referer": additional_data.get("referer", "Unknown") if additional_data else "Unknown"
        }
        
        credentials = self.load_credentials()
        credentials.append(capture)
        self.save_credentials(credentials)
        
        # Update campaign stats
        if campaign_id:
            campaigns = self.load_campaigns()
            for campaign in campaigns:
                if campaign["id"] == campaign_id:
                    campaign["captures"] = campaign.get("captures", 0) + 1
                    break
            self.save_campaigns(campaigns)
        
        # Update global metrics
        self._update_metrics("captures", 1)
        
        return capture
    
    def load_credentials(self):
        """Load captured credentials from file"""
        try:
            with open(self.credentials_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def save_credentials(self, credentials):
        """Save credentials to file"""
        with open(self.credentials_file, 'w') as f:
            json.dump(credentials, f, indent=2)
    
    def record_click(self, campaign_id=None, additional_data=None):
        """Record a phishing link click"""
        click_data = {
            "id": str(uuid.uuid4()),
            "timestamp": datetime.now().isoformat(),
            "campaign_id": campaign_id,
            "ip_address": additional_data.get("ip_address", "Unknown") if additional_data else "Unknown",
            "user_agent": additional_data.get("user_agent", "Unknown") if additional_data else "Unknown",
            "referer": additional_data.get("referer", "Unknown") if additional_data else "Unknown"
        }
        
        # Load existing clicks
        clicks = self.load_clicks()
        clicks.append(click_data)
        
        # Save clicks
        clicks_file = os.path.join(self.data_dir, "clicks.json")
        with open(clicks_file, 'w') as f:
            json.dump(clicks, f, indent=2)
        
        # Update campaign stats
        if campaign_id:
            campaigns = self.load_campaigns()
            for campaign in campaigns:
                if campaign["id"] == campaign_id:
                    campaign["clicks"] = campaign.get("clicks", 0) + 1
                    break
            self.save_campaigns(campaigns)
        
        # Update global metrics
        self._update_metrics("clicks", 1)
        
        return click_data
    
    def load_clicks(self):
        """Load click data"""
        clicks_file = os.path.join(self.data_dir, "clicks.json")
        try:
            with open(clicks_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def create_victim_session(self, campaign_id=None):
        """Create a victim session for tracking"""
        session = {
            "id": str(uuid.uuid4()),
            "campaign_id": campaign_id,
            "created_at": datetime.now().isoformat(),
            "status": "active",
            "clicked_phishing": False,
            "submitted_credentials": False,
            "viewed_education": False
        }
        
        victims = self.load_victims()
        victims.append(session)
        self.save_victims(victims)
        
        return session
    
    def update_victim_session(self, session_id, updates):
        """Update a victim session"""
        victims = self.load_victims()
        for victim in victims:
            if victim["id"] == session_id:
                victim.update(updates)
                break
        self.save_victims(victims)
    
    def load_victims(self):
        """Load victim session data"""
        try:
            with open(self.victims_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def save_victims(self, victims):
        """Save victim session data"""
        with open(self.victims_file, 'w') as f:
            json.dump(victims, f, indent=2)
    
    def load_metrics(self):
        """Load global metrics"""
        try:
            with open(self.metrics_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"total_campaigns": 0, "total_clicks": 0, "total_captures": 0}
    
    def save_metrics(self, metrics):
        """Save global metrics"""
        with open(self.metrics_file, 'w') as f:
            json.dump(metrics, f, indent=2)
    
    def _update_metrics(self, metric_name, increment=1):
        """Update a specific metric"""
        metrics = self.load_metrics()
        if metric_name in metrics:
            metrics[metric_name] += increment
        else:
            metrics[metric_name] = increment
        self.save_metrics(metrics)
    
    def get_analytics_data(self):
        """Get comprehensive analytics data"""
        campaigns = self.load_campaigns()
        credentials = self.load_credentials()
        clicks = self.load_clicks()
        victims = self.load_victims()
        metrics = self.load_metrics()
        
        # Calculate success rates
        total_clicks = len(clicks)
        total_captures = len(credentials)
        success_rate = (total_captures / total_clicks * 100) if total_clicks > 0 else 0
        
        # Group data by campaign
        campaign_stats = {}
        for campaign in campaigns:
            campaign_id = campaign["id"]
            campaign_stats[campaign_id] = {
                "campaign": campaign,
                "clicks": len([c for c in clicks if c.get("campaign_id") == campaign_id]),
                "captures": len([c for c in credentials if c.get("campaign_id") == campaign_id])
            }
        
        return {
            "summary": {
                "total_campaigns": len(campaigns),
                "total_clicks": total_clicks,
                "total_captures": total_captures,
                "success_rate": success_rate
            },
            "campaigns": campaign_stats,
            "recent_activity": {
                "recent_clicks": clicks[-10:] if clicks else [],
                "recent_captures": credentials[-10:] if credentials else []
            },
            "timeline_data": self._generate_timeline_data(clicks, credentials)
        }
    
    def _generate_timeline_data(self, clicks, captures):
        """Generate timeline data for visualizations"""
        # Group clicks and captures by date
        from collections import defaultdict
        
        clicks_by_date = defaultdict(int)
        captures_by_date = defaultdict(int)
        
        for click in clicks:
            date = click["timestamp"][:10]  # Get date part (YYYY-MM-DD)
            clicks_by_date[date] += 1
        
        for capture in captures:
            date = capture["timestamp"][:10]
            captures_by_date[date] += 1
        
        # Combine data
        all_dates = set(clicks_by_date.keys()) | set(captures_by_date.keys())
        timeline = []
        
        for date in sorted(all_dates):
            timeline.append({
                "date": date,
                "clicks": clicks_by_date[date],
                "captures": captures_by_date[date]
            })
        
        return timeline
    
    def export_data(self, format="json"):
        """Export all data in specified format"""
        all_data = {
            "campaigns": self.load_campaigns(),
            "credentials": self.load_credentials(),
            "clicks": self.load_clicks(),
            "victims": self.load_victims(),
            "metrics": self.load_metrics(),
            "export_timestamp": datetime.now().isoformat()
        }
        
        if format == "json":
            export_file = os.path.join(self.data_dir, f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
            with open(export_file, 'w') as f:
                json.dump(all_data, f, indent=2)
            return export_file
        
        return None
    
    def clear_data(self, data_type="all"):
        """Clear specific data types"""
        if data_type == "all" or data_type == "campaigns":
            with open(self.campaigns_file, 'w') as f:
                json.dump([], f)
        
        if data_type == "all" or data_type == "credentials":
            with open(self.credentials_file, 'w') as f:
                json.dump([], f)
        
        if data_type == "all" or data_type == "clicks":
            clicks_file = os.path.join(self.data_dir, "clicks.json")
            with open(clicks_file, 'w') as f:
                json.dump([], f)
        
        if data_type == "all" or data_type == "victims":
            with open(self.victims_file, 'w') as f:
                json.dump([], f)
        
        if data_type == "all" or data_type == "metrics":
            with open(self.metrics_file, 'w') as f:
                json.dump({"total_campaigns": 0, "total_clicks": 0, "total_captures": 0}, f)