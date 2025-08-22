#!/usr/bin/env python3
"""
Deployment script for ModelScope MCP hosting
"""

import json
import os
import sys
import shutil
from pathlib import Path

def create_modelscope_config():
    """Create ModelScope-compatible configuration"""
    config = {
        "name": "xray-mcp-server",
        "version": "1.0.0",
        "description": "Xray vulnerability scanner MCP server",
        "author": "Xray MCP Team",
        "license": "MIT",
        "runtime": "python3.9",
        "entry_point": "server.py",
        "mcp_version": "0.1.0",
        "capabilities": {
            "tools": True,
            "resources": False,
            "prompts": False
        },
        "environment": {
            "XRAY_PATH": "xray",
            "XRAY_OUTPUT_DIR": "./xray-results"
        },
        "requirements": [
            "python>=3.7"
        ],
        "tools": [
            {
                "name": "scan_url",
                "description": "Scan a URL for vulnerabilities",
                "category": "security"
            }
        ]
    }
    
    with open('modelscope.json', 'w') as f:
        json.dump(config, f, indent=2)
    
    print("✓ Created modelscope.json")

def create_deployment_package():
    """Create deployment package for ModelScope"""
    # Create deployment directory
    deploy_dir = Path('modelscope-deploy')
    if deploy_dir.exists():
        shutil.rmtree(deploy_dir)
    deploy_dir.mkdir()
    
    # Copy necessary files
    files_to_copy = [
        'server.py',
        'requirements.txt',
        'README.md',
        'modelscope.json'
    ]
    
    for file in files_to_copy:
        if Path(file).exists():
            shutil.copy(file, deploy_dir)
            print(f"✓ Copied {file}")
    
    # Create deployment README
    deploy_readme = """# Xray MCP Server for ModelScope

## Deployment Instructions

1. Upload this package to ModelScope MCP hosting platform
2. Configure environment variables if needed:
   - XRAY_PATH: Path to xray binary
   - XRAY_OUTPUT_DIR: Directory for scan results
   - XRAY_CONFIG: Path to xray configuration file (optional)

## Usage

Once deployed, the MCP server will be available for use with:
- scan_url: Scan URLs for vulnerabilities

## Requirements

- Python 3.7+
- xray binary installed on the system
"""
    
    with open(deploy_dir / 'DEPLOY_README.md', 'w') as f:
        f.write(deploy_readme)
    
    print("✓ Created deployment package in 'modelscope-deploy' directory")

def main():
    """Main deployment preparation"""
    print("Preparing Xray MCP Server for ModelScope deployment")
    print("=" * 50)
    
    # Create ModelScope configuration
    create_modelscope_config()
    
    # Create deployment package
    create_deployment_package()
    
    print("\n✅ Deployment preparation complete!")
    print("\nNext steps:")
    print("1. Review the modelscope.json configuration")
    print("2. Upload the contents of 'modelscope-deploy' to ModelScope")
    print("3. Follow ModelScope's MCP hosting documentation")

if __name__ == "__main__":
    main()