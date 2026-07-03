# 安装指南

## 前置条件

- [Claude Code](https://claude.ai/code) 已安装并配置
- Python 3.8+（用于 skill-manager.py 工具）
- Git（可选，用于版本管理）

## 安装步骤

### 方式一：从 GitHub 安装（推荐）

```bash
git clone https://github.com/你的用户名/teacher-scene-skill.git
cd teacher-scene-skill
```

### 方式二：手动安装

将仓库文件下载到本地任意目录。

### 方式三：作为 Claude Code 的 Skill 安装

将 `SKILL.md` 的路径配置到 Claude Code 的 `settings.json` 中：

```json
{
  "skills": {
    "teacher-scene-skill": {
      "path": "/你的路径/teacher-scene-skill/SKILL.md"
    }
  }
}
```

配置后，在 Claude Code 中使用以下命令加载：

```
/skill teacher-scene-skill
```

或直接加载 SKILL.md 文件：

```
/load /路径/teacher-scene-skill/SKILL.md
```

## 验证安装

启动后，输入 `/browse` 或"浏览库"，如果能看到 Skill 列表，说明安装成功。

## 目录结构说明

```
teacher-scene-skill/
├── SKILL.md                  # 主入口文件（加载此文件即启动系统）
├── prompts/                  # Prompt 模板（无需修改）
├── skill-library/            # Skill 仓库（萃取成果存放处）
│   └── index.json            # 索引文件
├── tools/                    # 工具脚本
│   └── skill-manager.py      # 库管理工具
├── README.md                 # 中文说明
├── README_EN.md              # English README
└── INSTALL.md                # 本文件
```

## 卸载

1. 从 Claude Code 配置中移除 skill 路径
2. 删除仓库目录即可

## 常见问题

**Q: 提示 "Python 未找到"？**
A: 确保 Python 3 已安装且可在命令行中通过 `python3` 或 `python` 调用。

**Q: 中文路径出现乱码？**
A: 所有 Skill 文件路径已统一使用英文命名，确保跨平台兼容性。

**Q: 如何贡献新的 Skill？**
A: 使用 `/extract` 命令启动萃取流程，系统会自动引导你完成。