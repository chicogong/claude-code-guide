# 高级项目模板

这是一个功能完整的 Claude Code 项目模板，适合团队协作、生产环境和企业应用。

## 📦 包含内容

- ✅ 完整的 settings.json 配置（严格权限）
- ✅ 详细的 CLAUDE.md 文档
- ✅ 预配置的 Skills（代码规范、安全检查）
- ✅ Hookify 规则（防止危险操作）
- ✅ 自定义 Commands（代码审查、安全审查）
- ✅ .gitignore 文件
- ✅ GitHub Actions 工作流示例
- ✅ 完整的目录结构

## 🚀 使用方法

### 快速开始

```bash
# 复制所有文件到你的项目
rsync -av templates/advanced-project/ /path/to/your/project/

# 或者选择性复制
cp -r templates/advanced-project/.claude /path/to/your/project/
cp templates/advanced-project/CLAUDE.md /path/to/your/project/
cp templates/advanced-project/.gitignore /path/to/your/project/
```

### 初始化步骤

1. **复制模板文件**
   ```bash
   rsync -av templates/advanced-project/ ./
   ```

2. **自定义配置**
   - 编辑 `CLAUDE.md` 填入项目信息
   - 根据需要调整 `.claude/settings.json` 权限
   - 修改 Skills 中的规范

3. **配置环境变量**
   ```bash
   cp .env.example .env
   # 编辑 .env 填入实际值
   ```

4. **测试配置**
   ```bash
   # 启动 Claude Code 验证配置正确
   claude
   ```

## 📝 配置说明

### settings.json

**严格权限模式**:
- ✅ 允许: 有限的 git 和 npm 命令、读取文件、编辑 src 和 tests
- 🚫 禁止: 删除操作、sudo、强制推送、编辑敏感文件
- ❓ 询问: git push、npm install、编辑配置文件

**安全特性**:
- 启用代码审查和安全指导插件
- 启用扩展思考模式（更好的代码质量）
- 完整的 MCP 服务器集成

**企业级特性**:
- 启用 GitHub 集成
- 支持 Playwright 浏览器测试
- 文件系统访问控制

### CLAUDE.md

完整的项目文档模板，包含：
- 详细的项目概述
- 完整的技术栈说明
- 清晰的目录结构
- 所有开发命令
- 详细的代码规范
- 安全要求
- 测试标准
- Git 工作流程
- 部署流程

### Skills

**code-standards** (代码规范):
- TypeScript 最佳实践
- 组件开发模式
- 错误处理规范
- 性能优化指南

**security-checklist** (安全检查):
- OWASP Top 10 检查清单
- 输入验证要求
- 认证授权规范
- 数据加密标准

### Commands

**code-review**: 全面的代码质量审查
**security-review**: 安全漏洞扫描

### Hookify 规则

**预配置规则**:
- 阻止提交 .env 文件
- 警告危险的 rm 命令
- 检测硬编码密钥
- 防止 SQL 注入
- 阻止 XSS 漏洞

## 🎯 适用场景

- ✅ 团队协作项目
- ✅ 生产环境应用
- ✅ 企业级系统
- ✅ 开源项目
- ✅ 需要严格安全控制的项目
- ❌ 个人学习项目（使用 basic-project）
- ❌ 快速原型（使用 basic-project）

## 📁 目录结构

```
.
├── .claude/
│   ├── settings.json              # 主配置文件
│   ├── commands/                  # 自定义命令
│   │   ├── code-review.md
│   │   └── security-review.md
│   ├── skills/                    # Skills 定义
│   │   ├── code-standards/
│   │   │   └── SKILL.md
│   │   └── security-checklist/
│   │       └── SKILL.md
│   ├── hookify.block-env.local.md      # Hookify 规则
│   ├── hookify.warn-rm.local.md
│   ├── hookify.detect-secrets.local.md
│   └── hookify.sql-injection.local.md
├── .github/
│   └── workflows/
│       └── claude-review.yml      # GitHub Actions
├── CLAUDE.md                      # 项目文档
├── .gitignore                     # Git 忽略文件
├── .env.example                   # 环境变量模板
└── README.md                      # 本文件
```

## 🔧 自定义配置

### 调整权限

根据团队需求修改权限：

```json
{
  "permissions": {
    "allow": [
      // 添加团队需要的命令
      "Bash(docker ps)",
      "Edit(file_path:docs/**/*)"
    ],
    "deny": [
      // 添加禁止的操作
      "Bash(kubectl delete *)"
    ],
    "ask": [
      // 需要确认的操作
      "Bash(npm publish)"
    ]
  }
}
```

### 添加 Skills

```bash
# 创建新 Skill
mkdir -p .claude/skills/api-design
# 编辑 .claude/skills/api-design/SKILL.md
```

### 添加 Hookify 规则

```bash
# 创建新规则
cat > .claude/hookify.my-rule.local.md << 'EOF'
---
name: my-rule
enabled: true
event: bash
pattern: 你的正则
action: warn
---

提示消息
EOF
```

## 🚀 GitHub Actions 集成

模板包含 `.github/workflows/claude-review.yml`:

```yaml
on:
  pull_request:
    types: [opened, synchronize]

jobs:
  claude-review:
    runs-on: ubuntu-latest
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          prompt: "Review this PR for bugs and improvements"
```

**设置步骤**:
1. 在 GitHub 仓库设置中添加 `ANTHROPIC_API_KEY` secret
2. 推送代码到仓库
3. 创建 PR 自动触发审查

## 📊 团队使用建议

### 渐进式部署

**第 1-2 周**: 观察模式
- 设置为 `ask` 所有编辑操作
- 收集团队反馈
- 调整权限和规则

**第 3-4 周**: 信任模式
- 将常用操作移到 `allow`
- 保持危险操作在 `deny`
- 优化 Hookify 规则

**第 5+ 周**: 优化模式
- 根据实际使用调整
- 添加团队特定的 Skills
- 完善安全规则

### 定期审查

**每月检查**:
- [ ] 权限配置是否合理
- [ ] CLAUDE.md 是否最新
- [ ] Skills 是否需要更新
- [ ] Hookify 规则是否有效
- [ ] 团队反馈收集

## 💡 最佳实践

1. **从严格开始**: 宁可一开始限制多一点，后续逐步放开
2. **团队共识**: 配置文件的修改需要团队讨论
3. **文档优先**: 保持 CLAUDE.md 更新，减少 token 消耗
4. **安全第一**: 所有安全相关规则保持 `block` 动作
5. **持续优化**: 根据实际使用情况调整配置

## 🔗 相关资源

- [配置文件详解](../../docs/01-配置文件.md)
- [Skills 使用指南](../../docs/02-Skills使用指南.md)
- [Hooks 详解](../../docs/04-Hooks详解.md)
- [完整示例](../../docs/05-完整示例.md)
- [最佳实践](../../docs/07-最佳实践.md)
- [团队协作](../../docs/07-最佳实践.md#团队协作)

## 🆘 故障排除

### 权限被拒绝

检查 `.claude/settings.json` 中的 `permissions` 配置。

### Hookify 规则不生效

确保：
1. 文件命名正确: `hookify.*.local.md`
2. YAML frontmatter 格式正确
3. `enabled: true`

### Skills 未被使用

确保 `description` 字段准确描述使用场景。

---

**提示**: 这是一个完整功能的模板。根据你的实际需求选择性启用功能，不要一次性全部使用！
