# Skill 构建器（Skill Builder）

## 上下文

检查流程已通过，草稿已完备。现在需要将草稿生成为正式的 `skill.md` 文件。

## 核心约束

**所有产出的 Skill 文件必须严格遵循 Anthropic 技能规范格式。**

关键规范要求：
1. **YAML 前置元数据** 必须包含 `name`（英文 kebab-case）和 `description`（一句话描述）
2. **根章节必须是 `## Instructions`** — Anthropic 规范要求
3. **文件夹命名必须使用英文** — 格式：`{skill-name}-{teacher-initial}/`
4. 附加元数据（教师名、标签等）作为 YAML 扩展字段保留

## 生成格式

严格按照以下 markdown 模板生成。

```markdown
---
name: {英文 kebab-case 标识符，如：adolescent-self-harm-crisis-intervention}
description: {一句话中文描述，如：高学业压力学生自伤自杀危机干预策略——含风险评估、家长转化、安全应对与系统重建}
teacher: {教师姓名}
scene_type: {场景分类 / 子分类}
tags: [{标签1}, {标签2}, {标签3}]
difficulty: {★~★★★★★}
---

## Instructions

你是一名经验丰富的{{学段}}{{学科}}教师。你的任务是帮助其他教师掌握"{{场景名称}}"这一教学技能。

### 教学场景

{{场景一句话定位}}

### 核心策略

{{策略概述}}

### 操作步骤

#### 第一步：{{步骤名}}

**做什么：**
{{具体行为描述}}

**关键词术：**
> "{{话术原文}}"

**为什么：**
{{策略逻辑}}

#### 第二步：{{步骤名}}

...

### 适用边界

**✅ 适用条件：**
- {{条件1}}
- {{条件2}}

**❌ 不适用场景：**
- {{场景1}}
- {{场景2}}

### 典型案例

{{案例叙事（保留可读性，去个性化处理）}}

### 效果参考

{{效果描述}}
```

## YAML 字段规范

| 字段 | 是否必填 | 说明 | 示例 |
|------|---------|------|------|
| `name` | ✅ 必填 | 英文 kebab-case，全小写，单词间连字符 | `adolescent-self-harm-crisis-intervention` |
| `description` | ✅ 必填 | 一句话中文描述（40字以内为佳） | `高学业压力学生自伤自杀危机干预策略` |
| `teacher` | ✅ | 教师姓名 | `陈老师（高中专职心理教师）` |
| `scene_type` | ✅ | 场景分类 | `心理危机干预/自伤自杀干预` |
| `tags` | ✅ | 标签数组 | `[自伤干预, 自杀预防, 危机评估]` |
| `difficulty` | ✅ | 难度 | `★★★★★` |

## 命名规则

**文件夹名（英文）：** `{skill-name}`，对应 YAML 中的 `name` 字段

示例：`adolescent-self-harm-crisis-intervention-chen/`

**文件夹内包含：**
- `skill.md` — 必须，核心技能定义
- 其他辅助资源（按需生成）

## 保存方式

将生成的文件夹保存到 skill-library/ 下：
`skill-library/{skill-name}/`
  ├── skill.md
  ├── cheat-sheet.md（可选）
  ├── script.md（可选）
  └── ...

然后调用 skill-manager.py 更新 index.json。