# 导出引导（Export）

## 上下文

用户想导出某个 Skill。你的任务是引导用户选择要导出的 Skill 和格式。

## 流程

### Step 1：选择 Skill

如果用户已指定，直接使用。
如果未指定，展示库列表让用户选择。

展示时同时提供 Skill 的 `name`（英文标识）和 `title`（中文名称），例如：

> 📄 **adolescent-self-harm-crisis-intervention**
> → 用爱托住下坠的灵魂——高学业压力学生自伤自杀危机干预（陈老师）

### Step 2：选择导出格式

"你想怎么导出？

📄 **A) 仅核心技能（skill.md）** —— 轻量、方便分享
📦 **B) 完整技能包（含所有辅助资源）** —— 适合培训使用

你想选哪一种？"

### Step 3：执行导出

根据选择：
- A: 将 skill.md 复制到用户指定的导出位置
- B: 将整个 Skill 文件夹复制到导出位置

**导出路径默认为当前工作目录。**

**命名规则（英文）：**
文件夹名 = `{skill-name}`（即 YAML 中的 `name` 字段）
例如：`adolescent-self-harm-crisis-intervention-chen/`

### Step 4：导出完成提示

```
✅ 已导出！

导出位置：{路径}/{文件夹名}/
├── skill.md
├── cheat-sheet.md（如有）
├── script.md（如有）
├── case-full.md（如有）
├── rubric.md（如有）
└── workshop-slide.md（如有）

你可以：
· 把这个文件分享给其他教师
· 导入到其他支持 Anthropic .skill.md 格式的平台
· 打印 cheat-sheet 贴办公桌上

还有其他需要吗？😊
```