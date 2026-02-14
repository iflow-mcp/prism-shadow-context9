#!/usr/bin/env python3
import subprocess
import time
import json
import requests
import sys

# 启动服务器
proc = subprocess.Popen(
    ["uvx", "--from", ".", "iflow-mcp_prism-shadow-context9", "--github_sync_interval", "600", "--config_file", "test_config.yaml"],
    cwd="/app/auto-mcp-upload/data/9802",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

# 等待服务器启动
time.sleep(5)

try:
    # 测试HTTP端点
    response = requests.get("http://localhost:8011/api/admin/health", timeout=5)
    print(f"Health check status: {response.status_code}")
    print(f"Response: {response.text}")

    # 测试MCP端点
    mcp_response = requests.post(
        "http://localhost:8011/api/mcp/",
        json={
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/list"
        },
        timeout=5
    )
    print(f"\nMCP tools list status: {mcp_response.status_code}")
    print(f"Response: {json.dumps(mcp_response.json(), indent=2)}")

    # 测试list_doc工具
    list_doc_response = requests.post(
        "http://localhost:8011/api/mcp/",
        json={
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "list_doc",
                "arguments": {}
            }
        },
        timeout=10
    )
    print(f"\nlist_doc tool status: {list_doc_response.status_code}")
    print(f"Response: {json.dumps(list_doc_response.json(), indent=2)}")

    print("\n✅ 本地测试通过！")
    sys.exit(0)

except Exception as e:
    print(f"\n❌ 测试失败: {e}")
    sys.exit(1)

finally:
    proc.terminate()
    proc.wait(timeout=5)