# 常见问题 FAQ

## 📋 目录

- [基础问题](#基础问题)
- [配置问题](#配置问题)
- [Skills 问题](#skills-问题)
- [Hooks 问题](#hooks-问题)
- [性能问题](#性能问题)
- [集成问题](#集成问题)

---

## 基础问题

### Q1: Claude Code 和普通 Claude 有什么区别？

**A:**
- **普通 Claude**: 网页聊天界面，适合一般对话和问答
- **Claude Code**: 专为编程设计的 CLI 工具，包含：
  - 文件操作权限
  - Git 集成
  - 命令行工具访问
  - 自定义 Skills 和 Hooks
  - MCP 服务器集成
  - 项目记忆（CLAUDE.md）

### Q2: 需要付费吗？

**A:** Claude Code 本身免费，但需要 Anthropic API 密钥：
- 免费额度：每月有限调用
- Pro 订阅：更多 token 和优先访问
- 企业版：无限制使用 + 高级功能

### Q3: 支持哪些编程语言？

**A:** Claude Code 支持所有主流编程语言：
- JavaScript/TypeScript
- Python
- Java/Kotlin
- Go
- Rust
- C/C++
- PHP
- Ruby
- 等等...

### Q4: 可以在团队中使用吗？

**A:** 可以！推荐做法：
1. 提交 `.claude/settings.json` 到 Git（团队配置）
2. 添加 `.claude/settings.local.json` 到 `.gitignore`（个人配置）
3. 共享 CLAUDE.md 和 Skills
4. 使用统一的 Hooks 规范

---

## 配置问题

### Q5: 配置文件在哪里？

**A:** 有三个级别：
```
~/.claude/settings.json              # 全局配置
/项目/.claude/settings.json          # 项目配置
/项目/.claude/settings.local.json    # 本地配置（优先级最高）
```

### Q6: 如何限制 Claude 可以执行的命令？

**A:** 使用 `permissions` 配置：

```json
{
  "permissions": {
    "allow": [
      "Bash(git status)",
      "Bash(npm test)"
    ],
    "deny": [
      "Bash(rm *)",
      "Bash(sudo *)"
    ],
    "ask": [
      "Bash(git push)"
    ]
  }
}
```

### Q7: CLAUDE.md 文件是必需的吗？

**A:** 不是必需，但**强烈推荐**：
- 自动加载到每次对话
- 帮助 Claude 理解项目结构
- 减少重复说明
- 提高代码质量

**最佳实践**: 在项目根目录创建 CLAUDE.md，包含：
- 项目概述
- 开发命令
- 代码规范
- 常见陷阱

### Q8: 如何切换模型（Sonnet/Opus/Haiku）？

**A:** 在 settings.json 中设置：

```json
{
  "model": "claude-sonnet-4-5",      // 平衡性能和成本
  // "model": "claude-opus-4-5",     // 最强推理能力
  // "model": "claude-haiku",        // 最快速度
}
```

### Q9: 环境变量如何配置？

**A:** 两种方式：

**方式 1: settings.json**
```json
{
  "env": {
    "NODE_ENV": "development",
    "API_KEY": "your-key"
  }
}
```

**方式 2: 系统环境变量**
```bash
export ANTHROPIC_AUTH_TOKEN="your-token"
export CUSTOM_VAR="value"
```

---

## Skills 问题

### Q10: Skill 没有生效怎么办？

**A:** 检查以下项：

1. **文件位置正确**
   ```
   .claude/skills/{skill-name}/SKILL.md
   ```

2. **YAML frontmatter 格式正确**
   ```markdown
   ---
   name: my-skill
   description: 描述
   ---
   ```

3. **description 准确描述使用场景**
   ```yaml
   description: 当用户要求创建 React 组件时使用
   ```

4. **尝试手动调用**
   ```
   请参考 my-skill 来完成这个任务
   ```

### Q11: 如何知道 Skill 是否被使用？

**A:** Claude 使用 skill 时通常会提及：
```
根据 react-components skill 的指导，我会...
```

如果不确定，可以明确询问：
```
你使用了哪个 skill？
```

### Q12: 一个 Skill 文件可以有多大？

**A:**
- **推荐**: 500-2000 行
- **最大**: 无硬性限制，但过大会：
  - 增加 token 消耗
  - 影响加载速度
  - 降低相关性匹配

**最佳实践**: 将大型 skill 拆分为多个专注的小 skill

### Q13: Skills 和 CLAUDE.md 有什么区别？

**A:**

| CLAUDE.md | Skills |
|-----------|--------|
| 项目特定信息 | 通用领域知识 |
| 总是加载 | 按需加载 |
| 项目结构、规范 | 编码模式、最佳实践 |
| 一个项目一个 | 可以有多个 |

**使用建议**:
- CLAUDE.md: 项目概述、开发流程、特殊注意事项
- Skills: React 组件模式、API 设计规范、Git 提交格式

---

## Hooks 问题

### Q14: Hook 脚本必须用 Python 吗？

**A:** 不是！可以使用任何语言：
- Python (推荐，示例最多)
- Bash
- Node.js
- Go
- 任何可执行脚本

关键是返回正确的退出码：
- `0`: 允许
- `2`: 阻止并显示消息
- 其他: 错误

### Q15: Hook 脚本如何调试？

**A:**

**方法 1: 手动测试**
```bash
echo '{"tool_name":"Bash","command":"rm -rf /"}' | \
  python3 .claude/plugins/my-hooks/hooks/pretooluse.py
echo $?  # 查看退出码
```

**方法 2: 添加日志**
```python
import sys
# 写入 stderr（不影响 stdout）
print("Debug info", file=sys.stderr)
```

**方法 3: 临时禁用**
```yaml
---
name: my-rule
enabled: false  # 禁用规则
---
```

### Q16: Hookify 规则不生效？

**A:** 检查：

1. **文件命名**
   ```
   ✅ .claude/hookify.my-rule.local.md
   ❌ .claude/hookify.my-rule.md (缺少 .local)
   ❌ hookify.my-rule.local.md (位置错误)
   ```

2. **YAML 格式**
   ```yaml
   ---
   name: my-rule
   enabled: true
   event: bash|file|stop|prompt
   pattern: 正则表达式
   action: warn|block
   ---
   ```

3. **Hookify 插件已启用**
   ```json
   {
     "plugins": ["hookify"]
   }
   ```

### Q17: Hook 会影响性能吗？

**A:** 会有轻微影响：
- PreToolUse hook: 每次工具调用前执行
- 典型执行时间: < 100ms
- 设置 `timeout` 防止卡死

**优化建议**:
- 保持 hook 脚本简单快速
- 避免网络请求
- 使用缓存机制

---

## 性能问题

### Q18: 为什么对话越来越慢？

**A:** 原因：**Token 消耗过多**

**解决方案**:
1. **查看 token 使用率**（状态栏显示）
2. **75% 是最佳停止点**，不要推到 90%+
3. **使用 `/clear` 清空上下文**
4. **使用 `/compact` 压缩历史**

**预防措施**:
- 编写清晰的 CLAUDE.md（减少50-70% token）
- 分阶段处理任务
- 避免一次性处理大量文件

### Q19: 如何减少 Token 消耗？

**A:** 多种策略：

**1. 优化 CLAUDE.md**
```markdown
# ✅ 好的 CLAUDE.md
简洁、结构化、重点突出

# ❌ 差的 CLAUDE.md
冗长、重复、包含大量代码示例
```

**2. 使用 Skills 替代重复说明**
```
❌ 每次都说："React 组件要使用 TypeScript，命名用 PascalCase..."
✅ 创建 react-components skill，自动引用
```

**3. 分批处理**
```bash
# 不要一次处理 100 个文件
# 分成 10 批，每批 10 个
```

**4. 清理无用对话**
```
/clear  # 清空当前对话
/compact  # 压缩历史
```

### Q20: 200K token 够用吗？

**A:** 取决于任务复杂度：

| 任务类型 | Token 消耗 | 建议 |
|---------|-----------|------|
| 小 bug 修复 | 10-30K | 足够 |
| 新功能开发 | 50-100K | 足够 |
| 大型重构 | 150K+ | 需要分阶段 |
| 全栈应用 | 200K+ | 使用 Opus 4.5 (1M token) |

**提示**: Sonnet 4.5 支持 1M token 上下文窗口！

### Q21: 什么时候应该用 `/clear`？

**A:** 以下情况使用 `/clear`：

- ✅ 切换到新功能开发时
- ✅ Token 使用率超过 75%
- ✅ Claude 开始"遗忘"之前的修复
- ✅ 对话变得混乱或重复
- ❌ 当前任务还没完成时

---

## 集成问题

### Q22: 如何与 GitHub Actions 集成？

**A:** 两种方式：

**方式 1: GitHub App（推荐）**
```bash
/install-github-app
```

**方式 2: GitHub Actions**
```yaml
# .github/workflows/claude-review.yml
on: pull_request
jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

### Q23: 可以在 CI/CD 中使用 Hooks 吗？

**A:** 可以！Hooks 在 CI 环境中正常工作。

**示例：CI 中自动检查**
```yaml
# .github/workflows/checks.yml
- name: Run Claude Code checks
  run: |
    # Hooks 会自动执行
    claude code review
```

### Q24: 如何在 Monorepo 中使用？

**A:** 分层配置：

```
monorepo/
├── CLAUDE.md              # 整体架构
├── packages/
│   ├── api/
│   │   └── CLAUDE.md      # API 专用规范
│   └── web/
│       └── CLAUDE.md      # 前端专用规范
```

Claude 会递归读取所有 CLAUDE.md 文件。

**最佳实践**:
- 根目录: 通用规范和架构
- 子包目录: 特定规范和依赖

### Q25: 支持哪些 MCP 服务器？

**A:** 常用 MCP 服务器：

| 服务器 | 功能 |
|--------|------|
| `context7` | 查询最新文档 |
| `github` | GitHub API 操作 |
| `filesystem` | 文件系统访问 |
| `playwright` | 浏览器自动化 |
| `postgres` | PostgreSQL 操作 |
| `redis` | Redis 缓存 |
| `slack` | Slack 集成 |
| `brave-search` | 网页搜索 |

**启用方式**:
```json
{
  "enabledMcpjsonServers": [
    "github",
    "filesystem"
  ]
}
```

---

## 故障排除

### Q26: "Permission denied" 错误？

**A:** 检查权限配置：

```json
{
  "permissions": {
    "allow": [
      "Bash(git *)",      // 允许所有 git 命令
      "Edit(file_path:src/**/*)"  // 允许编辑 src 目录
    ]
  }
}
```

### Q27: 自定义命令不工作？

**A:** 常见问题：

1. **文件扩展名错误**
   ```
   ✅ .claude/commands/review.md
   ❌ .claude/commands/review.txt
   ```

2. **命令名包含空格**
   ```
   ✅ /code-review
   ❌ /code review
   ```

3. **文件为空**
   ```markdown
   # 命令必须有内容
   至少包含一行说明
   ```

### Q28: Skill 被忽略？

**A:**

**原因 1: Description 不够具体**
```yaml
❌ description: A useful skill
✅ description: React 组件开发模式和最佳实践
```

**原因 2: 文件位置错误**
```
✅ .claude/skills/my-skill/SKILL.md
❌ .claude/skills/SKILL.md
❌ .claude/my-skill.md
```

**原因 3: YAML 格式错误**
```yaml
---
name: my-skill  # 必需
description: xxx  # 必需
---
```

### Q29: Hook 脚本错误但没有提示？

**A:**

**调试步骤**:

1. **检查退出码**
   ```bash
   python3 hook.py
   echo $?
   ```

2. **查看 stderr 输出**
   ```python
   import sys
   print("Debug", file=sys.stderr)
   ```

3. **简化脚本测试**
   ```python
   # 最简单的 hook
   import sys
   sys.exit(0)  # 总是允许
   ```

### Q30: 在哪里获取帮助？

**A:**

**官方资源**:
- 文档: https://code.claude.com/docs
- GitHub Issues: https://github.com/anthropics/claude-code/issues
- Discord: Anthropic 社区

**学习资源**:
- 本教程: 查看 docs/ 目录
- 示例: 查看 examples/ 目录
- 最佳实践: docs/07-最佳实践.md

---

## 更多资源

- [配置文件详解](01-配置文件.md)
- [Skills 使用指南](02-Skills使用指南.md)
- [Hooks 详解](04-Hooks详解.md)
- [最佳实践](07-最佳实践.md)
- [高级功能](08-高级功能.md)

---

**还有问题？** 在 GitHub Issues 中提问或查看 [故障排除指南](09-故障排除.md)
