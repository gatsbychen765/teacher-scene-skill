#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import io

# Force UTF-8 output for Windows GBK terminals
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

"""
Skill Manager — 教师实践性知识萃取系统的库管理工具

功能：
- list: 列出所有 Skill
- add: 新增一个 Skill 到索引
- delete: 从索引中删除一个 Skill
- show: 显示 Skill 详情路径
- search: 搜索 Skill
"""

import json
import os
import sys
import argparse
from datetime import date


INDEX_FILE = "index.json"


def load_index(base_dir):
    """加载索引文件"""
    index_path = os.path.join(base_dir, INDEX_FILE)
    if not os.path.exists(index_path):
        return {"skills": []}
    with open(index_path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_index(base_dir, index):
    """保存索引文件"""
    index_path = os.path.join(base_dir, INDEX_FILE)
    # 创建标签索引
    tags_dir = os.path.join(base_dir, "tags")
    os.makedirs(tags_dir, exist_ok=True)

    # 更新按标签聚合
    tag_map = {}
    for skill in index["skills"]:
        for tag in skill.get("tags", []):
            if tag not in tag_map:
                tag_map[tag] = []
            tag_map[tag].append(skill["id"])

    for tag, skill_ids in tag_map.items():
        safe_tag = tag.replace("/", "-").replace("\\", "-")
        tag_path = os.path.join(tags_dir, f"{safe_tag}.md")
        with open(tag_path, "w", encoding="utf-8") as f:
            f.write(f"# {tag}\n\n")
            for sid in skill_ids:
                f.write(f"- {sid}\n")

    # 更新按教师聚合
    teachers_dir = os.path.join(base_dir, "teachers")
    os.makedirs(teachers_dir, exist_ok=True)

    teacher_map = {}
    for skill in index["skills"]:
        teacher = skill.get("teacher", "未知")
        if teacher not in teacher_map:
            teacher_map[teacher] = []
        teacher_map[teacher].append(skill["id"])

    for teacher, skill_ids in teacher_map.items():
        safe_teacher = teacher.replace("/", "-").replace("\\", "-")
        teacher_path = os.path.join(teachers_dir, f"{safe_teacher}.md")
        with open(teacher_path, "w", encoding="utf-8") as f:
            f.write(f"# {teacher} 的 Skill\n\n")
            for sid in skill_ids:
                f.write(f"- {sid}\n")

    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    return index_path


def cmd_list(args):
    """列出所有 Skill"""
    index = load_index(args.base_dir)
    skills = index.get("skills", [])

    if not skills:
        print("📂 Skill 库为空")
        return

    print(f"📂 Skill 库（共 {len(skills)} 个）\n")
    for i, skill in enumerate(skills, 1):
        print(f"  {i}. {skill.get('title', '未命名')}")
        print(f"     {skill.get('teacher', '未知')} · {skill.get('scene_type', '未分类')} · {skill.get('difficulty', '★')}")
        print(f"     {skill.get('summary', '')}")
        print()


def cmd_add(args):
    """新增一个 Skill 到索引"""
    index = load_index(args.base_dir)

    # 检查是否已存在
    for skill in index["skills"]:
        if skill["id"] == args.id:
            print(f"⚠️  Skill {args.id} 已存在，跳过")
            return

    new_skill = {
        "id": args.id,
        "title": args.title,
        "teacher": args.teacher,
        "scene_type": args.scene_type,
        "tags": args.tags.split(",") if args.tags else [],
        "subjects": args.subjects.split(",") if args.subjects else [],
        "grade_levels": args.grade_levels.split(",") if args.grade_levels else [],
        "difficulty": args.difficulty or "★",
        "created": str(date.today()),
        "version": 1,
        "summary": args.summary or ""
    }

    index["skills"].append(new_skill)
    save_index(args.base_dir, index)
    print(f"✅ 已添加 Skill: {args.title} (ID: {args.id})")


def cmd_delete(args):
    """从索引中删除一个 Skill"""
    index = load_index(args.base_dir)
    found = None
    for skill in index["skills"]:
        if skill["id"] == args.id:
            found = skill
            break

    if not found:
        print(f"⚠️  未找到 Skill: {args.id}")
        return

    index["skills"] = [s for s in index["skills"] if s["id"] != args.id]
    save_index(args.base_dir, index)
    print(f"🗑️  已删除 Skill: {found['title']} (ID: {args.id})")


def cmd_show(args):
    """显示 Skill 详情"""
    index = load_index(args.base_dir)
    found = None
    for skill in index["skills"]:
        if skill["id"] == args.id:
            found = skill
            break

    if not found:
        print(f"⚠️  未找到 Skill: {args.id}")
        return

    print(json.dumps(found, ensure_ascii=False, indent=2))

    # 显示文件路径
    skill_dir = os.path.join(args.base_dir, f"{found['teacher']}-{found['title'][:8]}...")
    print(f"\n💾 文件位置: skill-library/{found['teacher']}-{found['title'][:8]}.../skill.md")


def cmd_search(args):
    """搜索 Skill"""
    index = load_index(args.base_dir)
    keyword = args.keyword.lower()

    results = []
    for skill in index["skills"]:
        searchable = json.dumps(skill, ensure_ascii=False).lower()
        if keyword in searchable:
            results.append(skill)

    if not results:
        print(f"🔍 未找到匹配 '{args.keyword}' 的 Skill")
        return

    print(f"🔍 找到 {len(results)} 个匹配 '{args.keyword}' 的 Skill:\n")
    for i, skill in enumerate(results, 1):
        print(f"  {i}. {skill.get('title', '未命名')}")
        print(f"     {skill.get('teacher', '未知')} · {skill.get('scene_type', '未分类')}")
        print()


def main():
    parser = argparse.ArgumentParser(description="教师实践性知识萃取系统 — Skill 库管理")
    parser.add_argument("--base-dir", default=".",
                        help="skill-library 目录路径")

    subparsers = parser.add_subparsers(dest="action", help="可用操作")

    # list
    subparsers.add_parser("list", help="列出所有 Skill")

    # add
    add_parser = subparsers.add_parser("add", help="新增 Skill")
    add_parser.add_argument("--id", required=True, help="Skill ID")
    add_parser.add_argument("--title", required=True, help="标题")
    add_parser.add_argument("--teacher", required=True, help="教师名")
    add_parser.add_argument("--scene-type", required=True, help="场景类型")
    add_parser.add_argument("--tags", default="", help="标签（逗号分隔）")
    add_parser.add_argument("--subjects", default="", help="学科（逗号分隔）")
    add_parser.add_argument("--grade-levels", default="", help="学段（逗号分隔）")
    add_parser.add_argument("--difficulty", default="★", help="难度等级")
    add_parser.add_argument("--summary", default="", help="一句话摘要")

    # delete
    del_parser = subparsers.add_parser("delete", help="删除 Skill")
    del_parser.add_argument("--id", required=True, help="Skill ID")

    # show
    show_parser = subparsers.add_parser("show", help="显示 Skill 详情")
    show_parser.add_argument("--id", required=True, help="Skill ID")

    # search
    search_parser = subparsers.add_parser("search", help="搜索 Skill")
    search_parser.add_argument("--keyword", required=True, help="搜索关键词")

    args = parser.parse_args()

    if args.action is None:
        parser.print_help()
        return

    actions = {
        "list": cmd_list,
        "add": cmd_add,
        "delete": cmd_delete,
        "show": cmd_show,
        "search": cmd_search,
    }

    actions[args.action](args)


if __name__ == "__main__":
    main()
