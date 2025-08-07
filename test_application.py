#!/usr/bin/env python3
"""
Test script for the Phishing Simulation Dashboard
This script tests all major components and functionality
"""

import sys
import os
import json
import requests
import time
from datetime import datetime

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

def test_data_manager():
    """Test the data manager functionality"""
    print("\n🧪 Testing Data Manager...")
    
    dm = DataManager()
    
    # Test campaign creation
    campaign = dm.create_campaign(
        name="Test Campaign",
        target_email="test@example.com",
        template_type="Google Login",
        attack_vector="Email Phishing"
    )
    
    print(f"✅ Campaign created: {campaign['id']}")
    
    # Test credential capture
    credential = dm.capture_credential(
        username="testuser@example.com",
        password="testpass123",
        campaign_id=campaign['id'],
        additional_data={
            "ip_address": "192.168.1.100",
            "user_agent": "Mozilla/5.0 (Test Browser)"
        }
    )
    
    print(f"✅ Credential captured: {credential['id']}")
    
    # Test analytics
    analytics = dm.get_analytics_data()
    print(f"✅ Analytics data: {analytics['summary']['total_campaigns']} campaigns")
    
    return True

def test_blackeye_manager():
    """Test BlackEye manager functionality"""
    print("\n🧪 Testing BlackEye Manager...")
    
    bem = BlackEyeManager()
    
    # Test installation
    if bem.install_blackeye():
        print("✅ BlackEye installation successful")
    else:
        print("❌ BlackEye installation failed")
        return False
    
    # Test server start
    if bem.start_server("google"):
        print("✅ BlackEye server started")
        
        # Wait a moment for server to start
        time.sleep(2)
        
        # Test server status
        status = bem.get_server_status()
        print(f"✅ Server status: {status}")
        
        # Stop server
        if bem.stop_server():
            print("✅ BlackEye server stopped")
        else:
            print("❌ Failed to stop BlackEye server")
            
    else:
        print("❌ Failed to start BlackEye server")
        return False
    
    return True

def test_tunnel_manager():
    """Test tunnel manager functionality"""
    print("\n🧪 Testing Tunnel Manager...")
    
    tm = TunnelManager()
    
    # Test installation
    if tm.install_localxpose():
        print("✅ LocalXpose installation successful")
    else:
        print("❌ LocalXpose installation failed")
        return False
    
    # Test tunnel creation
    tunnel_url = tm.create_tunnel(8080)
    if tunnel_url:
        print(f"✅ Tunnel created: {tunnel_url}")
        
        # Test tunnel status
        status = tm.get_tunnel_status()
        print(f"✅ Tunnel status: {status}")
        
        # Test phishing link generation
        phishing_link = tm.generate_phishing_link("google", "test-campaign")
        print(f"✅ Phishing link: {phishing_link}")
        
        # Stop tunnel
        if tm.stop_tunnel():
            print("✅ Tunnel stopped")
        else:
            print("❌ Failed to stop tunnel")
            
    else:
        print("❌ Failed to create tunnel")
        return False
    
    return True

def test_educational_content():
    """Test educational content functionality"""
    print("\n🧪 Testing Educational Content...")
    
    ec = EducationalContent()
    
    # Test phishing types data
    if ec.phishing_types:
        print(f"✅ Educational content loaded: {len(ec.phishing_types)} phishing types")
        for phishing_type in ec.phishing_types:
            print(f"  - {ec.phishing_types[phishing_type]['title']}")
    else:
        print("❌ No educational content found")
        return False
    
    return True

def test_streamlit_server():
    """Test if Streamlit server is responding"""
    print("\n🧪 Testing Streamlit Server...")
    
    try:
        response = requests.get("http://localhost:8502", timeout=10)
        if response.status_code == 200:
            print("✅ Streamlit server is responding")
            print(f"  - Status: {response.status_code}")
            print(f"  - Content-Type: {response.headers.get('Content-Type', 'Unknown')}")
            return True
        else:
            print(f"❌ Streamlit server returned status: {response.status_code}")
            return False
    except requests.RequestException as e:
        print(f"❌ Failed to connect to Streamlit server: {e}")
        return False

def test_file_structure():
    """Test if all required files exist"""
    print("\n🧪 Testing File Structure...")
    
    required_files = [
        "/app/app.py",
        "/app/blackeye_manager.py",
        "/app/tunnel_manager.py",
        "/app/data_manager.py",
        "/app/educational_content.py",
        "/app/requirements.txt"
    ]
    
    missing_files = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - Missing")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ All required files present")
        return True

def test_data_persistence():
    """Test data file creation and persistence"""
    print("\n🧪 Testing Data Persistence...")
    
    # Create data directory
    data_dir = "/app/data"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"✅ Created data directory: {data_dir}")
    
    # Test file creation
    test_data = {"test": "data", "timestamp": datetime.now().isoformat()}
    test_file = os.path.join(data_dir, "test.json")
    
    try:
        with open(test_file, 'w') as f:
            json.dump(test_data, f, indent=2)
        print(f"✅ Test file created: {test_file}")
        
        # Test file reading
        with open(test_file, 'r') as f:
            loaded_data = json.load(f)
        
        if loaded_data == test_data:
            print("✅ Data persistence working correctly")
            
            # Clean up test file
            os.remove(test_file)
            return True
        else:
            print("❌ Data corruption detected")
            return False
            
    except Exception as e:
        print(f"❌ File operation failed: {e}")
        return False

def run_all_tests():
    """Run all tests and provide summary"""
    print("🚀 Starting Phishing Simulation Dashboard Tests")
    print("=" * 60)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Data Persistence", test_data_persistence),
        ("Data Manager", test_data_manager),
        ("Educational Content", test_educational_content),
        ("BlackEye Manager", test_blackeye_manager),
        ("Tunnel Manager", test_tunnel_manager),
        ("Streamlit Server", test_streamlit_server)
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results[test_name] = result
        except Exception as e:
            print(f"❌ {test_name} failed with error: {e}")
            results[test_name] = False
    
    # Print summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    passed = 0
    failed = 0
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
        
        if result:
            passed += 1
        else:
            failed += 1
    
    print(f"\n📈 Total: {passed + failed} tests")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    
    if failed == 0:
        print("\n🎉 ALL TESTS PASSED! The application is ready for use.")
        return True
    else:
        print(f"\n⚠️  {failed} tests failed. Please review the errors above.")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)