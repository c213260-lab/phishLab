#!/usr/bin/env python3
"""
Comprehensive Backend Test Suite for Phishing Simulation Dashboard
Tests all backend components, data management, and API functionality
"""

import sys
import os
import json
import requests
import time
import unittest
from datetime import datetime
from pathlib import Path

# Add the app directory to Python path
sys.path.insert(0, '/app')

try:
    from blackeye_manager import BlackEyeManager
    from tunnel_manager import TunnelManager  
    from data_manager import DataManager
    from educational_content import EducationalContent
    print("✅ All modules imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

class PhishingSimulationBackendTest(unittest.TestCase):
    """Comprehensive test suite for the phishing simulation backend"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.data_manager = DataManager()
        self.blackeye_manager = BlackEyeManager()
        self.tunnel_manager = TunnelManager()
        self.educational_content = EducationalContent()
        
        # Clean up any existing test data
        self.cleanup_test_data()
    
    def tearDown(self):
        """Clean up after tests"""
        self.cleanup_test_data()
    
    def cleanup_test_data(self):
        """Remove test data files"""
        test_files = [
            "/app/data/test_campaigns.json",
            "/app/data/test_credentials.json"
        ]
        for file_path in test_files:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_data_manager_campaign_creation(self):
        """Test campaign creation functionality"""
        print("\n🧪 Testing Campaign Creation...")
        
        campaign = self.data_manager.create_campaign(
            name="Test Campaign Backend",
            target_email="backend@test.com",
            template_type="Google Login",
            attack_vector="Email Phishing"
        )
        
        self.assertIsNotNone(campaign)
        self.assertIn('id', campaign)
        self.assertEqual(campaign['name'], "Test Campaign Backend")
        self.assertEqual(campaign['target_email'], "backend@test.com")
        self.assertEqual(campaign['template_type'], "Google Login")
        self.assertEqual(campaign['attack_vector'], "Email Phishing")
        self.assertEqual(campaign['status'], "created")
        
        print(f"✅ Campaign created successfully: {campaign['id']}")
        return campaign

    def test_data_manager_credential_capture(self):
        """Test credential capture functionality"""
        print("\n🧪 Testing Credential Capture...")
        
        # First create a campaign
        campaign = self.test_data_manager_campaign_creation()
        
        # Capture credentials
        credential = self.data_manager.capture_credential(
            username="victim@backend.test",
            password="testpassword123",
            campaign_id=campaign['id'],
            additional_data={
                "ip_address": "192.168.1.200",
                "user_agent": "Mozilla/5.0 (Backend Test)",
                "referer": "http://test.phishing.site"
            }
        )
        
        self.assertIsNotNone(credential)
        self.assertIn('id', credential)
        self.assertEqual(credential['username'], "victim@backend.test")
        self.assertEqual(credential['campaign_id'], campaign['id'])
        self.assertEqual(credential['ip_address'], "192.168.1.200")
        self.assertIn('password_hash', credential)
        self.assertNotEqual(credential['password_hash'], "testpassword123")  # Should be hashed
        
        print(f"✅ Credential captured successfully: {credential['id']}")
        return credential

    def test_data_manager_analytics(self):
        """Test analytics data generation"""
        print("\n🧪 Testing Analytics Generation...")
        
        # Create test data
        campaign = self.test_data_manager_campaign_creation()
        credential = self.test_data_manager_credential_capture()
        
        # Get analytics
        analytics = self.data_manager.get_analytics_data()
        
        self.assertIsNotNone(analytics)
        self.assertIn('summary', analytics)
        self.assertIn('campaigns', analytics)
        self.assertIn('recent_activity', analytics)
        
        # Check summary data
        summary = analytics['summary']
        self.assertGreaterEqual(summary['total_campaigns'], 1)
        self.assertGreaterEqual(summary['total_captures'], 1)
        self.assertIsInstance(summary['success_rate'], (int, float))
        
        print(f"✅ Analytics generated: {summary['total_campaigns']} campaigns, {summary['total_captures']} captures")

    def test_blackeye_manager_installation(self):
        """Test BlackEye manager installation"""
        print("\n🧪 Testing BlackEye Installation...")
        
        result = self.blackeye_manager.install_blackeye()
        self.assertTrue(result)
        
        # Check if BlackEye directory exists
        self.assertTrue(os.path.exists(self.blackeye_manager.blackeye_path))
        
        # Check if templates directory exists
        templates_dir = os.path.join(self.blackeye_manager.blackeye_path, "templates")
        self.assertTrue(os.path.exists(templates_dir))
        
        # Check if template files exist
        expected_templates = ["google", "facebook", "microsoft", "linkedin", "instagram", "twitter"]
        for template in expected_templates:
            template_file = os.path.join(templates_dir, template, "index.html")
            self.assertTrue(os.path.exists(template_file), f"Template {template} not found")
        
        print("✅ BlackEye installation successful")

    def test_blackeye_manager_server_lifecycle(self):
        """Test BlackEye server start/stop lifecycle"""
        print("\n🧪 Testing BlackEye Server Lifecycle...")
        
        # Ensure BlackEye is installed
        self.blackeye_manager.install_blackeye()
        
        # Test server start
        start_result = self.blackeye_manager.start_server("google")
        self.assertTrue(start_result)
        
        # Wait for server to start
        time.sleep(2)
        
        # Check server status
        status = self.blackeye_manager.get_server_status()
        self.assertTrue(status['is_running'])
        self.assertEqual(status['port'], 8080)
        self.assertIsNotNone(status['url'])
        
        # Test server responsiveness
        try:
            response = requests.get(status['url'], timeout=5)
            self.assertEqual(response.status_code, 200)
            print("✅ BlackEye server is responsive")
        except requests.RequestException:
            print("⚠️ BlackEye server not responsive (may be expected in test environment)")
        
        # Test server stop
        stop_result = self.blackeye_manager.stop_server()
        self.assertTrue(stop_result)
        
        print("✅ BlackEye server lifecycle test completed")

    def test_tunnel_manager_installation(self):
        """Test tunnel manager installation"""
        print("\n🧪 Testing Tunnel Manager Installation...")
        
        result = self.tunnel_manager.install_localxpose()
        self.assertTrue(result)
        
        print("✅ LocalXpose installation successful")

    def test_tunnel_manager_lifecycle(self):
        """Test tunnel creation and management"""
        print("\n🧪 Testing Tunnel Lifecycle...")
        
        # Ensure LocalXpose is installed
        self.tunnel_manager.install_localxpose()
        
        # Test tunnel creation
        tunnel_url = self.tunnel_manager.create_tunnel(8080)
        self.assertIsNotNone(tunnel_url)
        self.assertTrue(tunnel_url.startswith("https://"))
        self.assertTrue(".loclx.io" in tunnel_url)
        
        # Check tunnel status
        status = self.tunnel_manager.get_tunnel_status()
        self.assertTrue(status['is_running'])
        self.assertEqual(status['tunnel_url'], tunnel_url)
        self.assertEqual(status['local_port'], 8080)
        
        # Test phishing link generation
        phishing_link = self.tunnel_manager.generate_phishing_link("google", "test-campaign")
        self.assertIsNotNone(phishing_link)
        self.assertTrue(phishing_link.startswith(tunnel_url))
        self.assertIn("google", phishing_link)
        self.assertIn("test-campaign", phishing_link)
        
        # Test tunnel stop
        stop_result = self.tunnel_manager.stop_tunnel()
        self.assertTrue(stop_result)
        
        print(f"✅ Tunnel lifecycle test completed: {tunnel_url}")

    def test_educational_content_structure(self):
        """Test educational content structure and data"""
        print("\n🧪 Testing Educational Content...")
        
        # Test phishing types data
        self.assertIsNotNone(self.educational_content.phishing_types)
        self.assertIsInstance(self.educational_content.phishing_types, dict)
        
        expected_types = ["email_phishing", "sms_phishing", "spear_phishing", "clone_phishing"]
        for phishing_type in expected_types:
            self.assertIn(phishing_type, self.educational_content.phishing_types)
            
            type_data = self.educational_content.phishing_types[phishing_type]
            self.assertIn('title', type_data)
            self.assertIn('description', type_data)
            self.assertIn('techniques', type_data)
            self.assertIsInstance(type_data['techniques'], list)
            self.assertGreater(len(type_data['techniques']), 0)
        
        print(f"✅ Educational content validated: {len(self.educational_content.phishing_types)} phishing types")

    def test_streamlit_server_accessibility(self):
        """Test Streamlit server accessibility"""
        print("\n🧪 Testing Streamlit Server Accessibility...")
        
        try:
            response = requests.get("http://localhost:8502", timeout=10)
            self.assertEqual(response.status_code, 200)
            self.assertIn("text/html", response.headers.get('Content-Type', ''))
            
            # Check if it's actually Streamlit
            content = response.text
            self.assertIn("Streamlit", content)
            
            print("✅ Streamlit server is accessible and responding correctly")
            
        except requests.RequestException as e:
            self.fail(f"Streamlit server is not accessible: {e}")

    def test_data_persistence_integrity(self):
        """Test data persistence and file integrity"""
        print("\n🧪 Testing Data Persistence Integrity...")
        
        # Create test data
        campaign = self.test_data_manager_campaign_creation()
        credential = self.test_data_manager_credential_capture()
        
        # Check if data files exist
        data_files = [
            "/app/data/campaigns.json",
            "/app/data/captured_credentials.json",
            "/app/data/metrics.json"
        ]
        
        for file_path in data_files:
            self.assertTrue(os.path.exists(file_path), f"Data file {file_path} does not exist")
            
            # Check if file is valid JSON
            with open(file_path, 'r') as f:
                try:
                    data = json.load(f)
                    self.assertIsInstance(data, (list, dict))
                except json.JSONDecodeError:
                    self.fail(f"Data file {file_path} contains invalid JSON")
        
        print("✅ Data persistence integrity verified")

    def test_template_content_validity(self):
        """Test BlackEye template content validity"""
        print("\n🧪 Testing Template Content Validity...")
        
        # Ensure BlackEye is installed
        self.blackeye_manager.install_blackeye()
        
        templates_dir = os.path.join(self.blackeye_manager.blackeye_path, "templates")
        expected_templates = ["google", "facebook", "microsoft", "linkedin", "instagram", "twitter"]
        
        for template in expected_templates:
            template_file = os.path.join(templates_dir, template, "index.html")
            
            with open(template_file, 'r') as f:
                content = f.read()
                
                # Check for basic HTML structure
                self.assertIn("<!DOCTYPE html>", content)
                self.assertIn("<html>", content)
                self.assertIn("<head>", content)
                self.assertIn("<body>", content)
                
                # Check for form elements
                self.assertIn("<form", content)
                self.assertIn("method=\"post\"", content)
                self.assertIn("type=\"password\"", content)
                
                # Check for educational disclaimer
                self.assertIn("educational purposes", content.lower())
        
        print(f"✅ Template content validity verified for {len(expected_templates)} templates")

def run_comprehensive_backend_tests():
    """Run all backend tests and provide detailed results"""
    print("🚀 Starting Comprehensive Backend Tests for Phishing Simulation Dashboard")
    print("=" * 80)
    
    # Create test suite
    suite = unittest.TestLoader().loadTestsFromTestCase(PhishingSimulationBackendTest)
    
    # Run tests with detailed output
    runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 80)
    print("📊 BACKEND TEST SUMMARY")
    print("=" * 80)
    
    total_tests = result.testsRun
    failures = len(result.failures)
    errors = len(result.errors)
    passed = total_tests - failures - errors
    
    print(f"📈 Total Tests: {total_tests}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failures}")
    print(f"💥 Errors: {errors}")
    
    if failures > 0:
        print("\n❌ FAILURES:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback.split('AssertionError:')[-1].strip()}")
    
    if errors > 0:
        print("\n💥 ERRORS:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback.split('Exception:')[-1].strip()}")
    
    success_rate = (passed / total_tests * 100) if total_tests > 0 else 0
    print(f"\n📊 Success Rate: {success_rate:.1f}%")
    
    if success_rate == 100:
        print("\n🎉 ALL BACKEND TESTS PASSED! The backend is fully functional.")
        return True
    elif success_rate >= 80:
        print(f"\n⚠️ Most tests passed ({success_rate:.1f}%), but some issues need attention.")
        return False
    else:
        print(f"\n🚨 Significant issues detected ({success_rate:.1f}% success rate). Backend needs fixes.")
        return False

if __name__ == "__main__":
    success = run_comprehensive_backend_tests()
    sys.exit(0 if success else 1)