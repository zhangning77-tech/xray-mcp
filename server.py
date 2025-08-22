#!/usr/bin/env python3
"""
Xray MCP Server - Complete implementation with all xray features
"""

import json
import sys
import os
import subprocess
import tempfile
from pathlib import Path
import logging
from datetime import datetime
import uuid
import threading
import signal
import atexit

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler('xray-mcp.log'), logging.StreamHandler(sys.stderr)]
)
logger = logging.getLogger('xray-mcp')

class XrayServer:
    def __init__(self):
        self.xray_path = os.environ.get('XRAY_PATH', 'xray')
        self.config_path = os.environ.get('XRAY_CONFIG', '')
        self.output_dir = os.environ.get('XRAY_OUTPUT_DIR', './xray-results')
        self.proxy_processes = {}
        self.active_scans = {}
        
        # Ensure output directory exists
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
        
        # Register cleanup on exit
        atexit.register(self.cleanup)
        signal.signal(signal.SIGTERM, self._signal_handler)
        signal.signal(signal.SIGINT, self._signal_handler)
        
        logger.info(f"Xray MCP Server initialized - xray_path: {self.xray_path}")
    
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        logger.info(f"Received signal {signum}, shutting down...")
        self.cleanup()
        sys.exit(0)
    
    def cleanup(self):
        """Clean up resources on shutdown"""
        logger.info("Cleaning up resources...")
        
        # Stop all proxy processes
        for port, proc in self.proxy_processes.items():
            try:
                proc.terminate()
                proc.wait(timeout=5)
            except:
                proc.kill()
            logger.info(f"Stopped proxy on port {port}")
        
        # Cancel active scans
        for scan_id, proc in self.active_scans.items():
            try:
                proc.terminate()
                proc.wait(timeout=5)
            except:
                proc.kill()
            logger.info(f"Cancelled scan {scan_id}")
        
    def handle_initialize(self, params):
        return {
            "protocolVersion": "0.1.0",
            "capabilities": {"tools": {}, "resources": {}, "prompts": {}},
            "serverInfo": {"name": "xray-mcp-server", "version": "1.0.0"}
        }
    
    def handle_tools_list(self, params):
        return {
            "tools": [
                {
                    "name": "scan_url",
                    "description": "Scan a URL for vulnerabilities",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "url": {"type": "string", "description": "Target URL to scan"},
                            "options": {
                                "type": "object",
                                "properties": {
                                    "plugins": {
                                        "type": "array",
                                        "items": {"type": "string"},
                                        "description": "Specific plugins to enable"
                                    },
                                    "poc": {
                                        "type": "array",
                                        "items": {"type": "string"},
                                        "description": "Specific POCs to run"
                                    },
                                    "level": {
                                        "type": "integer",
                                        "description": "Scan level (1-5)",
                                        "minimum":