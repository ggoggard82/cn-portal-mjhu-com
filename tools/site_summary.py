def generate_site_summary():
    site_data = {
        "portal": {
            "name": "CN Portal",
            "url": "https://cn-portal-mjhu.com",
            "tags": ["portal", "entertainment", "games"],
            "keywords": ["麻将胡了", "娱乐", "在线"],
            "description": "一个综合性的在线娱乐平台，提供多种休闲游戏体验。"
        }
    }

    def build_summary(site_info):
        parts = []
        parts.append(f"站点名称: {site_info['name']}")
        parts.append(f"URL: {site_info['url']}")
        parts.append(f"标签: {', '.join(site_info['tags'])}")
        parts.append(f"核心关键词: {', '.join(site_info['keywords'])}")
        parts.append(f"简要说明: {site_info['description']}")
        return "\n".join(parts)

    summary_line = []
    summary_line.append("=" * 40)
    summary_line.append("站点资料结构化摘要")
    summary_line.append("=" * 40)
    for key, value in site_data.items():
        summary_line.append(f"\n[{key.upper()}]")
        summary_line.append(build_summary(value))
    summary_line.append("\n" + "=" * 40)
    return "\n".join(summary_line)

def format_keyword_list(keywords, prefix="关键词"):
    formatted = [f"{prefix}: {kw}" for kw in keywords]
    return "\n".join(formatted)

def list_all_tags(data_dict):
    all_tags = set()
    for site in data_dict.values():
        all_tags.update(site.get("tags", []))
    return sorted(all_tags)

def main():
    summary = generate_site_summary()
    print(summary)

    print("\n[额外信息]")
    print(format_keyword_list(["麻将胡了", "在线娱乐", "休闲游戏"], "关键词"))
    print("\n所有站点标签列表:")
    tags = list_all_tags({"portal": {
        "name": "CN Portal",
        "url": "https://cn-portal-mjhu.com",
        "tags": ["portal", "entertainment", "games"],
        "keywords": ["麻将胡了", "娱乐", "在线"],
        "description": "一个综合性的在线娱乐平台，提供多种休闲游戏体验。"
    }})
    print(", ".join(tags))

if __name__ == "__main__":
    main()