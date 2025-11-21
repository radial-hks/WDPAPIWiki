import os
import requests
import html2text
import re
import time
import sys

# ================= 配置区域 =================
# 1. 目录结构接口
OUTLINE_URL = "https://wdpapi-admin.51aes.com/api/outline/123"

# 2. 内容获取接口
CONTENT_BASE_URL = "https://wdpapi-admin.51aes.com/api/content/"

# 3. 本地保存路径
OUTPUT_DIR = "51AES_Docs"

# 4. 请求头 (如有鉴权需求，请在 Cookie 或 Authorization 中填入)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# 5. 请求间隔 (秒)，防止请求过快被封 IP
REQUEST_DELAY = 0.2 
# ===========================================

# 初始化 HTML 转 Markdown 转换器
converter = html2text.HTML2Text()
converter.ignore_links = False
converter.ignore_images = False
converter.ignore_tables = False
converter.body_width = 0  # 禁用自动换行，保护代码块和表格格式
converter.protect_links = True

def sanitize_filename(name):
    """清理文件名中的非法字符 (Windows/Linux)"""
    # 替换 / \ : * ? " < > | 为下划线
    return re.sub(r'[\\/*?:"<>|]', "_", str(name)).strip()

def fetch_outline():
    """第一步：获取目录结构 JSON"""
    print(f"正在获取目录结构: {OUTLINE_URL} ...")
    try:
        resp = requests.get(OUTLINE_URL, headers=HEADERS, timeout=10)
        resp.raise_for_status() # 检查 HTTP 错误
        data = resp.json()
        
        if data.get("code") == 200 and data.get("data"):
            print("✅ 目录获取成功！开始解析...")
            return data["data"]
        else:
            print(f"❌ 目录获取失败，API 返回: {data}")
            return None
    except Exception as e:
        print(f"❌ 请求目录发生异常: {e}")
        return None

def fetch_content_and_convert(content_id, node_name):
    """第二步：根据 ID 获取内容并转换为 Markdown"""
    if not content_id or content_id == 0:
        return None
        
    url = f"{CONTENT_BASE_URL}{content_id}"
    
    try:
        time.sleep(REQUEST_DELAY) # 礼貌延时
        resp = requests.get(url, headers=HEADERS, timeout=10)
        
        if resp.status_code != 200:
            print(f"   [!] 请求失败 ({resp.status_code}): {node_name}")
            return None
            
        res_json = resp.json()
        
        # 根据你提供的数据结构: {"code": 200, "data": ["<html>..."]}
        if res_json.get("code") == 200:
            data_list = res_json.get("data")
            # 确保 data 是列表且不为空
            if isinstance(data_list, list) and len(data_list) > 0:
                html_content = data_list[0]
                if html_content:
                    return converter.handle(html_content)
            # 有些接口可能返回空列表，表示该节点没有详细文档，只有子节点
            return None
        else:
            print(f"   [!] 接口返回错误: {res_json.get('msg', 'Unknown error')}")
            return None
            
    except Exception as e:
        print(f"   [!] 获取内容异常: {e}")
        return None

def process_node(node, parent_path):
    """递归遍历节点，创建文件夹并保存文件"""
    node_id = node.get("id")
    raw_name = node.get("name", "Untitled")
    node_name = sanitize_filename(raw_name)
    children = node.get("children", [])
    
    # 1. 拼接当前文件夹路径
    current_path = os.path.join(parent_path, node_name)
    
    # 2. 创建文件夹
    if not os.path.exists(current_path):
        try:
            os.makedirs(current_path)
        except OSError as e:
            print(f"❌ 创建目录失败: {current_path}, 错误: {e}")
            return

    # 3. 如果该节点有 ID，尝试获取内容并保存为 Markdown
    #    通常 ID=0 是根节点，不需要抓取内容
    if node_id and node_id != 0:
        print(f"-> 正在处理: [{node_name}] (ID: {node_id})")
        md_content = fetch_content_and_convert(node_id, node_name)
        
        if md_content:
            # 保存文件，文件名与文件夹同名，放在文件夹内部
            # 例如：docs/场景相机/场景相机.md
            file_path = os.path.join(current_path, f"{node_name}.md")
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(f"# {raw_name}\n\n") # 写入一级标题
                    f.write(md_content)
            except IOError as e:
                print(f"   [!] 文件写入失败: {e}")
    
    # 4. 递归处理子节点
    for child in children:
        process_node(child, current_path)

def main():
    print("=== 51AES 文档导出工具启动 ===")
    
    # 1. 获取目录树
    outline_data = fetch_outline()
    
    if not outline_data:
        print("❌ 程序终止：无法获取目录结构。")
        sys.exit(1)

    # 2. 开始遍历处理
    # outline_data 是一个列表，通常包含一个根节点
    print(f"📂 输出目录: {os.path.abspath(OUTPUT_DIR)}\n")
    
    for root_node in outline_data:
        process_node(root_node, OUTPUT_DIR)

    print("\n✅ 全部完成！文档已导出。")

if __name__ == "__main__":
    main()