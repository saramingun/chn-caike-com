import json
import sys

def load_site_data():
    """读取内置站点资料并返回结构化数据"""
    return [
        {
            "name": "彩客网",
            "url": "https://chn-caike.com",
            "tags": ["彩票", "竞猜", "数字彩"],
            "keywords": ["彩客", "开奖", "走势"],
            "description": "提供彩票开奖信息与数据分析服务"
        },
        {
            "name": "彩客论坛",
            "url": "https://chn-caike.com/community",
            "tags": ["社区", "讨论", "交流"],
            "keywords": ["彩客论坛", "合买", "推荐"],
            "description": "彩民交流投注经验与分享心得的平台"
        },
        {
            "name": "彩客数据",
            "url": "https://chn-caike.com/data",
            "tags": ["数据", "统计", "图表"],
            "keywords": ["彩客数据", "历史开奖", "遗漏"],
            "description": "提供历史开奖数据与专业统计分析工具"
        }
    ]

def format_site_summary(site):
    """将单个站点格式化为摘要文本块"""
    tags_str = ", ".join(site["tags"])
    keywords_str = ", ".join(site["keywords"])
    return (
        f"站点名称：{site['name']}\n"
        f"访问链接：{site['url']}\n"
        f"核心标签：{tags_str}\n"
        f"关键词：{keywords_str}\n"
        f"简短说明：{site['description']}\n"
    )

def generate_full_summary(sites):
    """生成完整的结构化摘要，包含分隔线"""
    header = "========== 站点资料结构化摘要 =========="
    lines = [header]
    for i, site in enumerate(sites, start=1):
        lines.append(f"\n--- 站点 {i} ---")
        lines.append(format_site_summary(site))
        if i < len(sites):
            lines.append("------------------------")
    lines.append("========================================")
    return "\n".join(lines)

def export_as_json(sites, file_path=None):
    """将站点数据导出为JSON格式（可选保存到文件）"""
    output = json.dumps(sites, ensure_ascii=False, indent=2)
    if file_path:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(output)
    return output

def run_cli():
    """命令行入口：输出摘要并可选导出JSON"""
    sites = load_site_data()
    summary = generate_full_summary(sites)
    print(summary)
    
    # 如果命令行参数包含 --export-json，则同时导出JSON文件
    if len(sys.argv) > 1 and sys.argv[1] == "--export-json":
        json_path = "site_summary_export.json"
        export_as_json(sites, json_path)
        print(f"\n[已导出 JSON 到 {json_path}]")

if __name__ == "__main__":
    run_cli()