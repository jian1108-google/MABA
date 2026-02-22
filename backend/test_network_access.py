#!/usr/bin/env python3
"""
Test script to verify network accessibility
Run this to check if backend is accessible from network
"""

import socket
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading

def get_local_ip():
    """Get local IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

class TestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(b'{"status":"network_test","message":"Backend is accessible from network"}')
    
    def log_message(self, format, *args):
        # Suppress default logging
        pass

def test_port(port):
    """Test if port is accessible"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex(('0.0.0.0', port))
    sock.close()
    return result == 0

def main():
    local_ip = get_local_ip()
    port = 8001
    
    print("🔍 Network Accessibility Test")
    print("=" * 50)
    print(f"Local IP: {local_ip}")
    print(f"Testing port {port}...")
    
    # Test if port is in use
    if test_port(port):
        print(f"✅ Port {port} is accessible")
        print(f"\n📡 Backend should be accessible at:")
        print(f"   http://{local_ip}:{port}")
        print(f"   http://localhost:{port}")
        print(f"\n📱 From iPhone, try:")
        print(f"   http://{local_ip}:{port}/health")
    else:
        print(f"❌ Port {port} is not accessible")
        print("   Make sure backend is running with --host 0.0.0.0")
    
    print("\n" + "=" * 50)
    print("Test complete!")

if __name__ == "__main__":
    main()

