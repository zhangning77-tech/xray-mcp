#!/usr/bin/env python3
"""
Test script for Xray MCP Server
"""

import json
import sys

def send_request(request):
    """Send a request to the MCP server via stdin and read response"""
    print(json.dumps(request))
    sys.stdout.flush()
    # In actual use, the server would respond via stdout
    # This is just for testing the request format

def test_initialize():
    """Test initialize request"""
    request = {
        "jsonrpc": "2.0",
        "method": "initialize",
        "params": {
            "protocolVersion": "0.1.0",
            "capabilities": {}
        },
        "id": 1
    }
    print("Testing initialize:")
    send_request(request)

def test_tools_list():
    """Test tools/list request"""
    request = {
        "jsonrpc": "2.0",
        "method": "tools/list",
        "params": {},
        "id": 2
    }
    print("\nTesting tools/list:")
    send_request(request)

def test_scan_url():
    """Test scan_url tool"""
    request = {
        "jsonrpc": "2.0",
        "method": "tools/call",
        "params": {
            "name": "scan_url",
            "arguments": {
                "url": "https://example.com",
                "options": {
                    "level": 3
                }
            }
        },
        "id": 3
    }
    print("\nTesting scan_url:")
    send_request(request)

if __name__ == "__main__":
    print("Xray MCP Server Test Requests")
    print("=" * 50)
    print("These are example requests that would be sent to the server.")
    print("To test the actual server, pipe these to the server process.")
    print("=" * 50)
    
    test_initialize()
    test_tools_list()
    test_scan_url()