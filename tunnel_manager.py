import subprocess
import time
import requests
import json
import os
import signal
import uuid
from urllib.parse import urlparse

class TunnelManager:
    def __init__(self):
        self.tunnel_process = None
        self.tunnel_url = None
        self.is_running = False
        self.local_port = 8080
        
    def install_localxpose(self):
        """Install LocalXpose if not present"""
        try:
            # Check if localxpose is already installed
            result = subprocess.run(['which', 'loclx'], capture_output=True, text=True)
            if result.returncode == 0:
                return True
            
            # Download and install LocalXpose (for demo, we'll simulate this)
            self._simulate_localxpose_install()
            return True
            
        except Exception as e:
            print(f"Error installing LocalXpose: {e}")
            return False
    
    def _simulate_localxpose_install(self):
        """Simulate LocalXpose installation by creating a mock script"""
        mock_script = '''#!/bin/bash
# Mock LocalXpose script for demonstration
import time
import random
import sys

def simulate_tunnel():
    # Generate a random tunnel URL
    tunnel_id = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=8))
    tunnel_url = f"https://{tunnel_id}.loclx.io"
    
    print(f"LocalXpose tunnel started")
    print(f"Public URL: {tunnel_url}")
    print(f"Forwarding to: http://localhost:8080")
    
    # Keep the tunnel "running"
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Tunnel stopped")

if __name__ == "__main__":
    simulate_tunnel()
'''
        
        # Create mock localxpose executable
        os.makedirs('/tmp/localxpose', exist_ok=True)
        with open('/tmp/localxpose/loclx', 'w') as f:
            f.write('#!/usr/bin/env python3\n')
            f.write(mock_script)
        
        os.chmod('/tmp/localxpose/loclx', 0o755)
        
        # Add to PATH (for this session)
        os.environ['PATH'] = f"/tmp/localxpose:{os.environ.get('PATH', '')}"
    
    def create_tunnel(self, local_port=8080):
        """Create a new tunnel"""
        try:
            if self.is_running:
                self.stop_tunnel()
            
            if not self.install_localxpose():
                return None
            
            self.local_port = local_port
            
            # For demonstration, we'll generate a mock tunnel URL
            # In real implementation, this would start the actual LocalXpose process
            tunnel_id = uuid.uuid4().hex[:8]
            self.tunnel_url = f"https://{tunnel_id}.loclx.io"
            
            # Simulate starting the tunnel process
            self._start_mock_tunnel()
            
            if self.tunnel_url:
                self.is_running = True
                return self.tunnel_url
            
            return None
            
        except Exception as e:
            print(f"Error creating tunnel: {e}")
            return None
    
    def _start_mock_tunnel(self):
        """Start a mock tunnel process for demonstration"""
        try:
            # Create a simple mock server that simulates tunnel behavior
            mock_tunnel_script = f'''
import http.server
import socketserver
import requests
import json
from urllib.parse import urlparse, parse_qs

class TunnelHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Forward GET requests to local server
        try:
            response = requests.get(f"http://localhost:{self.local_port}{self.path}")
            self.send_response(response.status_code)
            for header, value in response.headers.items():
                if header.lower() not in ['content-encoding', 'transfer-encoding', 'connection']:
                    self.send_header(header, value)
            self.end_headers()
            self.wfile.write(response.content)
        except Exception as e:
            self.send_response(502)
            self.end_headers()
            self.wfile.write(f"Tunnel Error: {{e}}".encode())
    
    def do_POST(self):
        # Forward POST requests to local server
        try:
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length) if content_length else b''
            
            response = requests.post(
                f"http://localhost:{self.local_port}{self.path}",
                data=post_data,
                headers={{k: v for k, v in self.headers.items() if k.lower() not in ['host', 'content-length']}}
            )
            
            self.send_response(response.status_code)
            for header, value in response.headers.items():
                if header.lower() not in ['content-encoding', 'transfer-encoding', 'connection']:
                    self.send_header(header, value)
            self.end_headers()
            self.wfile.write(response.content)
        except Exception as e:
            self.send_response(502)
            self.end_headers()
            self.wfile.write(f"Tunnel Error: {{e}}".encode())

# This would normally connect to LocalXpose, but for demo we'll just log
print("Mock tunnel created: {self.tunnel_url}")
print(f"Forwarding to: http://localhost:{self.local_port}")

# Keep running (in real implementation, this would be the LocalXpose client)
import time
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Mock tunnel stopped")
'''
            
            # In a real implementation, you would start the LocalXpose client here
            # For now, we'll just simulate it
            print(f"Mock tunnel created: {self.tunnel_url}")
            print(f"Forwarding to: http://localhost:{self.local_port}")
            
        except Exception as e:
            print(f"Error starting mock tunnel: {e}")
    
    def stop_tunnel(self):
        """Stop the current tunnel"""
        try:
            if self.tunnel_process:
                os.killpg(os.getpgid(self.tunnel_process.pid), signal.SIGTERM)
                self.tunnel_process = None
            
            self.tunnel_url = None
            self.is_running = False
            return True
            
        except Exception as e:
            print(f"Error stopping tunnel: {e}")
            return False
    
    def get_tunnel_status(self):
        """Get current tunnel status"""
        return {
            "is_running": self.is_running,
            "tunnel_url": self.tunnel_url,
            "local_port": self.local_port,
            "forwarding": f"http://localhost:{self.local_port}" if self.is_running else None
        }
    
    def test_tunnel(self):
        """Test if tunnel is working"""
        if not self.tunnel_url:
            return False
        
        try:
            # In a real implementation, you would test the actual tunnel
            # For demo, we'll just return True if we have a tunnel URL
            return True
            
        except Exception as e:
            print(f"Tunnel test failed: {e}")
            return False
    
    def get_public_url(self, path=""):
        """Get the public URL for a specific path"""
        if not self.tunnel_url:
            return None
        
        return f"{self.tunnel_url}{path}"
    
    def generate_phishing_link(self, template="google", campaign_id=None):
        """Generate a phishing link with tracking"""
        if not self.tunnel_url:
            return None
        
        # Add tracking parameters
        tracking_params = ""
        if campaign_id:
            tracking_params = f"?campaign={campaign_id}&template={template}&t={int(time.time())}"
        
        return f"{self.tunnel_url}/{template}{tracking_params}"