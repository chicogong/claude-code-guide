# Skills 示例

这个目录包含可直接使用的 Skill 模板。

## 使用方法

1. **复制到项目**：
   ```bash
   cp -r examples/skills/example-skill .claude/skills/
   ```

2. **自定义内容**：
   - 修改 frontmatter 中的 `name` 和 `description`
   - 更新 Skill 正文内容
   - 添加具体的示例代码

3. **测试 Skill**：
   - 向 Claude 提出相关任务
   - 观察是否自动引用 Skill 内容

## Skill 模板说明

### example-skill

通用 Skill 模板，包含：
- ✅ 完整的 YAML frontmatter
- ✅ 清晰的章节结构
- ✅ 代码示例对比
- ✅ 检查清单

## 创建新 Skill

```bash
# 创建新 Skill 目录
mkdir -p .claude/skills/my-skill

# 复制模板
cp examples/skills/example-skill/SKILL.md .claude/skills/my-skill/

# 编辑内容
# 修改 my-skill/SKILL.md
```

## 更多资源

- [Skills 使用指南](../../docs/02-Skills使用指南.md)
- [实战示例](../../docs/02-Skills使用指南.md#实战示例)
