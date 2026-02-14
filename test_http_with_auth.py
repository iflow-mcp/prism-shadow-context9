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
    # 创建API key
    admin_response = requests.post(
        "http://localhost:8011/api/admin/login",
        json={
            "username": "ctx9-admin",
            "password": "88888888"
        },
        timeout=5
    )
    print(f"Admin login status: {admin_response.status_code}")
    if admin_response.status_code == 200:
        admin_token = admin_response.json().get("access_token")
        print(f"Admin token: {admin_token[:20]}...")

        # 创建API key
        create_key_response = requests.post(
            "http://localhost:8011/api/admin/api-keys",
            headers={"Authorization": f"Bearer {admin_token}"},
            json={
                "name": "test_key",
                "description": "Test API key",
                "repo_ids": [1]  # 假设第一个repo ID是1
            },
            timeout=5
        )
        print(f"\nCreate API key status: {create_key_response.status_code}")
        if create_key_response.status_code in [200, 201]:
            result = create_key_response.json()
            api_key = result.get("key_value")
            print(f"API key: {api_key[:20]}...")

            # 测试MCP端点
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Accept": "application/json, text/event-stream"
            }
            mcp_response = requests.post(
                "http://localhost:8011/api/mcp/",
                headers=headers,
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
                headers=headers,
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

            # 检查工具数量
            if mcp_response.status_code == 200:
                tools = mcp_response.json().get("result", {}).get("tools", [])
                print(f"\n✅ 本地测试通过！发现 {len(tools)} 个工具")
                sys.exit(0)
            else:
                print(f"\n❌ MCP tools list failed")
                sys.exit(1)
        else:
            print(f"\n❌ Create API key failed: {create_key_response.text}")
            sys.exit(1)
    else:
        print(f"\n❌ Admin login failed: {admin_response.text}")
        sys.exit(1)

except Exception as e:
    print(f"\n❌ 测试失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

finally:
    proc.terminate()
    proc.wait(timeout=5)
