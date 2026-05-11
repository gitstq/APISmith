#!/usr/bin/env python3
"""
APISmith - AI驱动的API设计与Mock一体化CLI工具
零依赖、轻量级、智能API开发助手

作者: APISmith Team
版本: 1.0.0
许可证: MIT
"""

import argparse
import json
import os
import re
import sys
import http.server
import socketserver
import threading
import time
import random
import string
from datetime import datetime, timedelta
from urllib.parse import parse_qs, urlparse
from pathlib import Path


__version__ = "1.0.0"
__author__ = "APISmith Team"


# ==================== 常量定义 ====================
DEFAULT_PORT = 8080
DEFAULT_HOST = "127.0.0.1"
CONFIG_FILE = "apismit.json"
OPENAPI_FILE = "openapi.yaml"

# HTTP状态码映射
HTTP_STATUS_CODES = {
    200: "OK",
    201: "Created",
    204: "No Content",
    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    500: "Internal Server Error",
    502: "Bad Gateway",
    503: "Service Unavailable"
}

# 智能Mock数据模板
MOCK_TEMPLATES = {
    "user": {
        "id": "uuid",
        "username": "username",
        "email": "email",
        "name": "name",
        "avatar": "avatar_url",
        "created_at": "datetime",
        "updated_at": "datetime"
    },
    "product": {
        "id": "uuid",
        "name": "product_name",
        "description": "sentence",
        "price": "price",
        "category": "category",
        "stock": "stock",
        "rating": "rating",
        "images": "image_urls"
    },
    "order": {
        "id": "uuid",
        "user_id": "uuid",
        "items": "order_items",
        "total": "price",
        "status": "order_status",
        "created_at": "datetime",
        "shipping_address": "address"
    },
    "post": {
        "id": "uuid",
        "title": "title",
        "content": "paragraph",
        "author": "name",
        "tags": "tags",
        "views": "views",
        "likes": "likes",
        "created_at": "datetime"
    }
}

# 数据生成器
def generate_uuid():
    """生成UUID"""
    chars = string.hexdigits[:16]
    return f"{''.join(random.choices(chars, k=8))}-{''.join(random.choices(chars, k=4))}-{''.join(random.choices(chars, k=4))}-{''.join(random.choices(chars, k=4))}-{''.join(random.choices(chars, k=12))}"

def generate_username():
    """生成用户名"""
    prefixes = ["tech", "dev", "code", "byte", "pixel", "neo", "cyber", "data", "cloud", "ai"]
    suffixes = ["master", "ninja", "guru", "wizard", "hero", "pro", "dev", "geek", "bot", "ai"]
    numbers = random.randint(1, 9999)
    return f"{random.choice(prefixes)}_{random.choice(suffixes)}{numbers}"

def generate_email():
    """生成邮箱"""
    domains = ["gmail.com", "outlook.com", "yahoo.com", "icloud.com", "proton.me", "qq.com", "163.com"]
    username = generate_username().replace("_", ".")
    return f"{username}@{random.choice(domains)}"

def generate_name():
    """生成姓名"""
    first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", 
                   "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
                   "张伟", "李娜", "王强", "刘洋", "陈明", "杨静", "赵磊", "黄婷"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
                  "Zhang", "Li", "Wang", "Liu", "Chen", "Yang", "Zhao", "Huang"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

def generate_sentence():
    """生成句子"""
    subjects = ["The system", "Our API", "This service", "The application", "Your request",
                "服务器", "系统", "API服务", "应用程序", "数据处理模块"]
    verbs = ["processes", "handles", "manages", "optimizes", "validates", "analyzes",
             "处理", "管理", "优化", "验证", "分析"]
    objects = ["data efficiently", "requests securely", "user information", "transactions",
               "complex operations", "大量数据", "用户请求", "业务逻辑", "系统资源", "并发连接"]
    return f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

def generate_paragraph():
    """生成段落"""
    return " ".join([generate_sentence() for _ in range(random.randint(3, 6))])

def generate_title():
    """生成标题"""
    adjectives = ["Amazing", "Complete", "Ultimate", "Smart", "Modern", "Advanced", "Powerful",
                  "强大的", "智能的", "现代化的", "高效的", "灵活的", "可靠的"]
    nouns = ["Guide", "Tutorial", "Reference", "Documentation", "Overview", "Introduction",
             "指南", "教程", "文档", "参考手册", "概述", "简介"]
    return f"{random.choice(adjectives)} {random.choice(nouns)}"

def generate_price():
    """生成价格"""
    return round(random.uniform(9.99, 999.99), 2)

def generate_stock():
    """生成库存"""
    return random.randint(0, 1000)

def generate_rating():
    """生成评分"""
    return round(random.uniform(1.0, 5.0), 1)

def generate_views():
    """生成浏览量"""
    return random.randint(100, 1000000)

def generate_likes():
    """生成点赞数"""
    return random.randint(10, 50000)

def generate_datetime():
    """生成日期时间"""
    days_ago = random.randint(0, 365)
    dt = datetime.now() - timedelta(days=days_ago)
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")

def generate_category():
    """生成分类"""
    categories = ["Electronics", "Clothing", "Food", "Books", "Home", "Sports", "Beauty", "Toys",
                  "电子产品", "服装", "食品", "图书", "家居", "运动", "美妆", "玩具"]
    return random.choice(categories)

def generate_order_status():
    """生成订单状态"""
    statuses = ["pending", "processing", "shipped", "delivered", "cancelled", "refunded",
                "待处理", "处理中", "已发货", "已送达", "已取消", "已退款"]
    return random.choice(statuses)

def generate_tags():
    """生成标签"""
    all_tags = ["python", "api", "web", "cloud", "ai", "data", "devops", "security",
                "Python", "API", "Web开发", "云计算", "人工智能", "大数据", "运维", "安全"]
    return random.sample(all_tags, random.randint(2, 5))

def generate_address():
    """生成地址"""
    streets = ["Main St", "Oak Ave", "Park Rd", "Elm St", "Maple Dr", "中山路", "建设大街", "解放路"]
    cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "北京", "上海", "广州", "深圳"]
    return {
        "street": f"{random.randint(1, 9999)} {random.choice(streets)}",
        "city": random.choice(cities),
        "zipcode": f"{random.randint(10000, 99999)}",
        "country": random.choice(["USA", "China", "UK", "Canada", "Germany"])
    }

def generate_image_url():
    """生成图片URL"""
    width = random.choice([200, 400, 600, 800])
    height = random.choice([200, 400, 600, 800])
    return f"https://picsum.photos/{width}/{height}?random={random.randint(1, 1000)}"

def generate_avatar_url():
    """生成头像URL"""
    return f"https://api.dicebear.com/7.x/avataaars/svg?seed={random.randint(1, 1000)}"

def generate_product_name():
    """生成产品名称"""
    adjectives = ["Premium", "Professional", "Smart", "Ultra", "Pro", "Advanced",
                  "高端", "专业版", "智能", "超级", "旗舰"]
    products = ["Wireless Headphones", "Smart Watch", "Laptop Stand", "USB Hub", "Monitor",
                "无线耳机", "智能手表", "笔记本支架", "USB集线器", "显示器"]
    return f"{random.choice(adjectives)} {random.choice(products)}"

def generate_order_items():
    """生成订单项"""
    items = []
    for _ in range(random.randint(1, 5)):
        items.append({
            "product_id": generate_uuid(),
            "product_name": generate_product_name(),
            "quantity": random.randint(1, 10),
            "unit_price": generate_price()
        })
    return items

def generate_image_urls():
    """生成图片URL列表"""
    return [generate_image_url() for _ in range(random.randint(1, 5))]

# 数据类型映射到生成函数
DATA_GENERATORS = {
    "uuid": generate_uuid,
    "username": generate_username,
    "email": generate_email,
    "name": generate_name,
    "sentence": generate_sentence,
    "paragraph": generate_paragraph,
    "title": generate_title,
    "price": generate_price,
    "stock": generate_stock,
    "rating": generate_rating,
    "views": generate_views,
    "likes": generate_likes,
    "datetime": generate_datetime,
    "category": generate_category,
    "order_status": generate_order_status,
    "tags": generate_tags,
    "address": generate_address,
    "image_url": generate_image_url,
    "avatar_url": generate_avatar_url,
    "product_name": generate_product_name,
    "order_items": generate_order_items,
    "image_urls": generate_image_urls
}


def generate_mock_data(template_name, count=1):
    """根据模板生成Mock数据"""
    if template_name not in MOCK_TEMPLATES:
        return None
    
    template = MOCK_TEMPLATES[template_name]
    results = []
    
    for _ in range(count):
        item = {}
        for key, data_type in template.items():
            if data_type in DATA_GENERATORS:
                item[key] = DATA_GENERATORS[data_type]()
        results.append(item)
    
    return results[0] if count == 1 else results


# ==================== 配置管理 ====================
class ConfigManager:
    """配置文件管理器"""
    
    def __init__(self, config_path=CONFIG_FILE):
        self.config_path = config_path
        self.config = self.load()
    
    def load(self):
        """加载配置"""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print(f"⚠️  配置文件格式错误，将创建新配置")
                return self._default_config()
        return self._default_config()
    
    def save(self):
        """保存配置"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def _default_config(self):
        """默认配置"""
        return {
            "version": __version__,
            "project": {
                "name": "",
                "description": "",
                "base_url": f"http://{DEFAULT_HOST}:{DEFAULT_PORT}"
            },
            "endpoints": [],
            "settings": {
                "delay": 0,
                "cors": True,
                "logging": True
            }
        }
    
    def add_endpoint(self, method, path, response, status=200, description=""):
        """添加端点"""
        endpoint = {
            "id": generate_uuid()[:8],
            "method": method.upper(),
            "path": path,
            "response": response,
            "status": status,
            "description": description,
            "created_at": datetime.now().isoformat()
        }
        
        # 检查是否已存在
        for i, ep in enumerate(self.config["endpoints"]):
            if ep["method"] == endpoint["method"] and ep["path"] == endpoint["path"]:
                self.config["endpoints"][i] = endpoint
                return endpoint
        
        self.config["endpoints"].append(endpoint)
        return endpoint
    
    def remove_endpoint(self, endpoint_id):
        """删除端点"""
        self.config["endpoints"] = [
            ep for ep in self.config["endpoints"] 
            if ep["id"] != endpoint_id
        ]
    
    def get_endpoint(self, method, path):
        """获取端点"""
        for ep in self.config["endpoints"]:
            if ep["method"] == method.upper() and self._match_path(ep["path"], path):
                return ep
        return None
    
    def _match_path(self, pattern, path):
        """匹配路径（支持参数）"""
        # 将 /users/:id 转换为 /users/[^/]+
        pattern_regex = re.sub(r':\w+', r'[^/]+', pattern)
        pattern_regex = f'^{pattern_regex}$'
        return re.match(pattern_regex, path) is not None


# ==================== Mock服务器 ====================
class MockHandler(http.server.BaseHTTPRequestHandler):
    """Mock请求处理器"""
    
    config_manager = None
    
    def log_message(self, format, *args):
        """自定义日志"""
        if self.config_manager and self.config_manager.config.get("settings", {}).get("logging", True):
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] {args[0]}")
    
    def _send_cors_headers(self):
        """发送CORS头"""
        if self.config_manager and self.config_manager.config.get("settings", {}).get("cors", True):
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, PATCH, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
    
    def do_OPTIONS(self):
        """处理OPTIONS请求"""
        self.send_response(200)
        self._send_cors_headers()
        self.end_headers()
    
    def do_GET(self):
        """处理GET请求"""
        self._handle_request("GET")
    
    def do_POST(self):
        """处理POST请求"""
        self._handle_request("POST")
    
    def do_PUT(self):
        """处理PUT请求"""
        self._handle_request("PUT")
    
    def do_DELETE(self):
        """处理DELETE请求"""
        self._handle_request("DELETE")
    
    def do_PATCH(self):
        """处理PATCH请求"""
        self._handle_request("PATCH")
    
    def _handle_request(self, method):
        """处理请求"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # 添加延迟模拟
        delay = self.config_manager.config.get("settings", {}).get("delay", 0)
        if delay > 0:
            time.sleep(delay / 1000)
        
        # 查找端点
        endpoint = self.config_manager.get_endpoint(method, path)
        
        if endpoint:
            self._send_json_response(endpoint["status"], endpoint["response"])
        else:
            # 返回404
            self._send_json_response(404, {
                "error": "Not Found",
                "message": f"Endpoint {method} {path} not found",
                "available_endpoints": self._list_endpoints()
            })
    
    def _send_json_response(self, status, data):
        """发送JSON响应"""
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self._send_cors_headers()
        self.end_headers()
        
        response_body = json.dumps(data, indent=2, ensure_ascii=False)
        self.wfile.write(response_body.encode('utf-8'))
    
    def _list_endpoints(self):
        """列出可用端点"""
        return [
            f"{ep['method']} {ep['path']}"
            for ep in self.config_manager.config.get("endpoints", [])
        ]


class MockServer:
    """Mock服务器"""
    
    def __init__(self, config_manager, host=DEFAULT_HOST, port=DEFAULT_PORT):
        self.config_manager = config_manager
        self.host = host
        self.port = port
        self.server = None
        self.thread = None
    
    def start(self):
        """启动服务器"""
        MockHandler.config_manager = self.config_manager
        
        self.server = socketserver.TCPServer((self.host, self.port), MockHandler)
        
        print(f"🚀 Mock服务器启动成功！")
        print(f"   地址: http://{self.host}:{self.port}")
        print(f"   端点数: {len(self.config_manager.config.get('endpoints', []))}")
        print(f"\n可用端点:")
        for ep in self.config_manager.config.get("endpoints", []):
            print(f"   {ep['method']:7} {ep['path']}")
        print(f"\n按 Ctrl+C 停止服务器\n")
        
        try:
            self.server.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 服务器已停止")
    
    def stop(self):
        """停止服务器"""
        if self.server:
            self.server.shutdown()


# ==================== OpenAPI生成器 ====================
class OpenAPIGenerator:
    """OpenAPI文档生成器"""
    
    def __init__(self, config_manager):
        self.config_manager = config_manager
    
    def generate(self):
        """生成OpenAPI 3.0规范"""
        config = self.config_manager.config
        
        openapi = {
            "openapi": "3.0.0",
            "info": {
                "title": config.get("project", {}).get("name", "API") or "API",
                "description": config.get("project", {}).get("description", ""),
                "version": "1.0.0"
            },
            "servers": [
                {
                    "url": config.get("project", {}).get("base_url", f"http://{DEFAULT_HOST}:{DEFAULT_PORT}")
                }
            ],
            "paths": {}
        }
        
        for ep in config.get("endpoints", []):
            path = ep["path"]
            method = ep["method"].lower()
            
            if path not in openapi["paths"]:
                openapi["paths"][path] = {}
            
            openapi["paths"][path][method] = {
                "summary": ep.get("description", f"{ep['method']} {path}"),
                "responses": {
                    str(ep["status"]): {
                        "description": HTTP_STATUS_CODES.get(ep["status"], "Success"),
                        "content": {
                            "application/json": {
                                "schema": self._infer_schema(ep["response"])
                            }
                        }
                    }
                }
            }
        
        return openapi
    
    def _infer_schema(self, data):
        """推断JSON Schema"""
        if isinstance(data, dict):
            schema = {
                "type": "object",
                "properties": {}
            }
            for key, value in data.items():
                schema["properties"][key] = self._infer_schema(value)
            return schema
        elif isinstance(data, list):
            if data:
                return {
                    "type": "array",
                    "items": self._infer_schema(data[0])
                }
            return {"type": "array"}
        elif isinstance(data, str):
            return {"type": "string"}
        elif isinstance(data, int):
            return {"type": "integer"}
        elif isinstance(data, float):
            return {"type": "number"}
        elif isinstance(data, bool):
            return {"type": "boolean"}
        else:
            return {"type": "object"}
    
    def to_yaml(self):
        """生成YAML格式"""
        openapi = self.generate()
        
        yaml_lines = []
        yaml_lines.append(f'openapi: "{openapi["openapi"]}"')
        yaml_lines.append("info:")
        yaml_lines.append(f'  title: "{openapi["info"]["title"]}"')
        yaml_lines.append(f'  description: "{openapi["info"]["description"]}"')
        yaml_lines.append(f'  version: "{openapi["info"]["version"]}"')
        
        yaml_lines.append("servers:")
        for server in openapi.get("servers", []):
            yaml_lines.append(f'  - url: "{server["url"]}"')
        
        yaml_lines.append("paths:")
        for path, methods in openapi.get("paths", {}).items():
            yaml_lines.append(f'  {path}:')
            for method, spec in methods.items():
                yaml_lines.append(f'    {method}:')
                yaml_lines.append(f'      summary: "{spec["summary"]}"')
                yaml_lines.append('      responses:')
                for status, response in spec["responses"].items():
                    yaml_lines.append(f'        {status}:')
                    yaml_lines.append(f'          description: "{response["description"]}"')
        
        return '\n'.join(yaml_lines)
    
    def save(self, filepath=OPENAPI_FILE):
        """保存OpenAPI文件"""
        yaml_content = self.to_yaml()
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(yaml_content)
        return filepath


# ==================== CLI命令 ====================
def cmd_init(args):
    """初始化项目"""
    config = ConfigManager()
    
    if args.name:
        config.config["project"]["name"] = args.name
    if args.description:
        config.config["project"]["description"] = args.description
    
    config.save()
    
    print(f"✅ 项目初始化成功！")
    print(f"   配置文件: {CONFIG_FILE}")
    print(f"   项目名称: {config.config['project']['name'] or '未命名'}")
    print(f"\n下一步:")
    print(f"   apismit add --method GET --path /users --template user")
    print(f"   apismit serve")


def cmd_add(args):
    """添加端点"""
    config = ConfigManager()
    
    # 生成响应数据
    if args.template:
        response = generate_mock_data(args.template, args.count)
    elif args.response:
        try:
            response = json.loads(args.response)
        except json.JSONDecodeError:
            response = {"message": args.response}
    else:
        response = {"message": "Success"}
    
    endpoint = config.add_endpoint(
        method=args.method,
        path=args.path,
        response=response,
        status=args.status,
        description=args.description or ""
    )
    
    config.save()
    
    print(f"✅ 端点添加成功！")
    print(f"   ID: {endpoint['id']}")
    print(f"   方法: {endpoint['method']}")
    print(f"   路径: {endpoint['path']}")
    print(f"   状态码: {endpoint['status']}")


def cmd_remove(args):
    """删除端点"""
    config = ConfigManager()
    config.remove_endpoint(args.id)
    config.save()
    print(f"✅ 端点 {args.id} 已删除")


def cmd_list(args):
    """列出端点"""
    config = ConfigManager()
    endpoints = config.config.get("endpoints", [])
    
    if not endpoints:
        print("📭 暂无端点配置")
        return
    
    print(f"📋 共 {len(endpoints)} 个端点:\n")
    print(f"{'ID':<10} {'Method':<8} {'Path':<30} {'Status':<8} {'Description'}")
    print("-" * 80)
    
    for ep in endpoints:
        desc = ep.get("description", "")[:20]
        print(f"{ep['id']:<10} {ep['method']:<8} {ep['path']:<30} {ep['status']:<8} {desc}")


def cmd_serve(args):
    """启动Mock服务器"""
    config = ConfigManager()
    
    host = args.host or DEFAULT_HOST
    port = args.port or DEFAULT_PORT
    
    # 更新配置
    config.config["project"]["base_url"] = f"http://{host}:{port}"
    config.save()
    
    server = MockServer(config, host, port)
    server.start()


def cmd_generate(args):
    """生成OpenAPI文档"""
    config = ConfigManager()
    generator = OpenAPIGenerator(config)
    
    filepath = args.output or OPENAPI_FILE
    generator.save(filepath)
    
    print(f"✅ OpenAPI文档已生成: {filepath}")
    
    if args.preview:
        print("\n预览:")
        print(generator.to_yaml()[:500] + "...")


def cmd_template(args):
    """列出可用模板"""
    print("📦 可用Mock数据模板:\n")
    
    for name, fields in MOCK_TEMPLATES.items():
        print(f"  {name}:")
        for field, data_type in fields.items():
            print(f"    - {field}: {data_type}")
        print()
    
    print("使用示例:")
    print('  apismit add --method GET --path /users --template user --count 3')


def cmd_test(args):
    """测试端点"""
    import urllib.request
    import urllib.error
    
    config = ConfigManager()
    base_url = config.config.get("project", {}).get("base_url", f"http://{DEFAULT_HOST}:{DEFAULT_PORT}")
    
    url = f"{base_url}{args.path}"
    
    try:
        req = urllib.request.Request(url, method=args.method)
        
        if args.data:
            req.add_header('Content-Type', 'application/json')
            req.data = args.data.encode('utf-8')
        
        with urllib.request.urlopen(req) as response:
            body = response.read().decode('utf-8')
            print(f"✅ {response.status} {response.reason}")
            print(f"\n响应内容:")
            print(body)
    
    except urllib.error.HTTPError as e:
        print(f"❌ {e.code} {e.reason}")
        print(e.read().decode('utf-8'))
    except Exception as e:
        print(f"❌ 请求失败: {e}")


def cmd_export(args):
    """导出配置"""
    config = ConfigManager()
    
    export_data = {
        "apismit_version": __version__,
        "exported_at": datetime.now().isoformat(),
        "config": config.config
    }
    
    filepath = args.file or f"apismit-export-{int(time.time())}.json"
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(export_data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ 配置已导出: {filepath}")


def cmd_import(args):
    """导入配置"""
    with open(args.file, 'r', encoding='utf-8') as f:
        import_data = json.load(f)
    
    config = ConfigManager()
    config.config = import_data.get("config", import_data)
    config.save()
    
    print(f"✅ 配置已导入: {args.file}")
    print(f"   项目: {config.config.get('project', {}).get('name', '未命名')}")
    print(f"   端点数: {len(config.config.get('endpoints', []))}")


def cmd_config(args):
    """查看/修改配置"""
    config = ConfigManager()
    
    if args.key:
        keys = args.key.split('.')
        value = config.config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                value = None
                break
        
        if args.value:
            # 设置值
            target = config.config
            for k in keys[:-1]:
                if k not in target:
                    target[k] = {}
                target = target[k]
            target[keys[-1]] = args.value
            config.save()
            print(f"✅ 配置已更新: {args.key} = {args.value}")
        else:
            # 显示值
            print(f"{args.key} = {json.dumps(value, indent=2, ensure_ascii=False)}")
    else:
        # 显示所有配置
        print(json.dumps(config.config, indent=2, ensure_ascii=False))


def main():
    """主入口"""
    parser = argparse.ArgumentParser(
        prog='apismit',
        description='🔧 APISmith - AI驱动的API设计与Mock一体化CLI工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  apismit init --name "My API" --description "用户管理系统API"
  apismit add --method GET --path /users --template user --count 5
  apismit add --method POST --path /users --response '{"id": "123"}' --status 201
  apismit serve --port 3000
  apismit generate --output api.yaml

更多信息: https://github.com/yourusername/apismit
        """
    )
    
    parser.add_argument('--version', action='version', version=f'%(prog)s {__version__}')
    
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # init 命令
    init_parser = subparsers.add_parser('init', help='初始化项目')
    init_parser.add_argument('--name', '-n', help='项目名称')
    init_parser.add_argument('--description', '-d', help='项目描述')
    init_parser.set_defaults(func=cmd_init)
    
    # add 命令
    add_parser = subparsers.add_parser('add', help='添加API端点')
    add_parser.add_argument('--method', '-m', required=True, 
                           choices=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'],
                           help='HTTP方法')
    add_parser.add_argument('--path', '-p', required=True, help='API路径')
    add_parser.add_argument('--response', '-r', help='响应数据(JSON)')
    add_parser.add_argument('--template', '-t', 
                           choices=list(MOCK_TEMPLATES.keys()),
                           help='使用Mock模板')
    add_parser.add_argument('--count', '-c', type=int, default=1,
                           help='生成数据数量(用于列表)')
    add_parser.add_argument('--status', '-s', type=int, default=200,
                           help='HTTP状态码')
    add_parser.add_argument('--description', '-d', help='端点描述')
    add_parser.set_defaults(func=cmd_add)
    
    # remove 命令
    remove_parser = subparsers.add_parser('remove', help='删除API端点')
    remove_parser.add_argument('id', help='端点ID')
    remove_parser.set_defaults(func=cmd_remove)
    
    # list 命令
    list_parser = subparsers.add_parser('list', help='列出所有端点')
    list_parser.set_defaults(func=cmd_list)
    
    # serve 命令
    serve_parser = subparsers.add_parser('serve', help='启动Mock服务器')
    serve_parser.add_argument('--host', default=DEFAULT_HOST, help='服务器主机')
    serve_parser.add_argument('--port', '-p', type=int, default=DEFAULT_PORT, help='服务器端口')
    serve_parser.set_defaults(func=cmd_serve)
    
    # generate 命令
    generate_parser = subparsers.add_parser('generate', help='生成OpenAPI文档')
    generate_parser.add_argument('--output', '-o', help='输出文件路径')
    generate_parser.add_argument('--preview', action='store_true', help='预览输出')
    generate_parser.set_defaults(func=cmd_generate)
    
    # template 命令
    template_parser = subparsers.add_parser('template', help='查看可用模板')
    template_parser.set_defaults(func=cmd_template)
    
    # test 命令
    test_parser = subparsers.add_parser('test', help='测试API端点')
    test_parser.add_argument('--method', '-m', default='GET',
                            choices=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'],
                            help='HTTP方法')
    test_parser.add_argument('--path', '-p', required=True, help='API路径')
    test_parser.add_argument('--data', '-d', help='请求体数据(JSON)')
    test_parser.set_defaults(func=cmd_test)
    
    # export 命令
    export_parser = subparsers.add_parser('export', help='导出配置')
    export_parser.add_argument('--file', '-f', help='导出文件路径')
    export_parser.set_defaults(func=cmd_export)
    
    # import 命令
    import_parser = subparsers.add_parser('import', help='导入配置')
    import_parser.add_argument('file', help='导入文件路径')
    import_parser.set_defaults(func=cmd_import)
    
    # config 命令
    config_parser = subparsers.add_parser('config', help='查看/修改配置')
    config_parser.add_argument('--key', '-k', help='配置键')
    config_parser.add_argument('--value', '-v', help='配置值')
    config_parser.set_defaults(func=cmd_config)
    
    args = parser.parse_args()
    
    if args.command:
        args.func(args)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
