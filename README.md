# Claude Code 完整使用指南

这是一份详尽的 Claude Code 使用教程，涵盖配置文件、Skills、Templates、Hooks 等核心功能。

## 📚 目录

### 核心文档

1. [**配置文件详解**](docs/01-配置文件.md) - 全面了解 Claude Code 的配置系统
   - settings.json 配置选项
   - CLAUDE.md 仓库指南文件
   - 环境变量和权限管理
   - MCP 服务器配置

2. [**Skills 使用指南**](docs/02-Skills使用指南.md) - 教会 Claude 领域特定知识
   - 什么是 Skills
   - 如何创建自定义 Skill
   - 实战示例和最佳实践
   - Skill 的自动调用机制

3. [**Templates 指南**](docs/03-Templates指南.md) - 快速启动项目的模板系统
   - 模板类型和用途
   - 如何使用和复制模板
   - 创建自定义项目模板
   - 插件（Plugins）系统

4. [**Hooks 详解**](docs/04-Hooks详解.md) - 自动化和策略执行
   - Hook 系统架构
   - PreToolUse、PostToolUse 等事件
   - 编写自定义 Hook 脚本
   - Hookify 规则系统

5. [**完整示例**](docs/05-完整示例.md) - 端到端的实战案例
   - 配置一个完整的项目
   - Skills + Hooks 结合使用
   - 真实场景应用

6. [**常见问题 FAQ**](docs/06-常见问题FAQ.md) - 疑难解答和常见问题
   - 基础问题
   - 配置问题
   - Skills、Hooks 常见问题
   - 性能优化
   - 故障排除

7. [**最佳实践**](docs/07-最佳实践.md) - 生产环境使用指南
   - 项目初始化
   - CLAUDE.md 编写规范
   - Token 管理策略
   - 团队协作最佳实践
   - 性能优化技巧

### 示例文件

- [**配置示例**](examples/settings/) - 各种 settings.json 配置示例
- [**Skill 示例**](examples/skills/) - 可直接使用的 Skill 模板
- [**Hook 示例**](examples/hooks/) - Hook 脚本示例
- [**Hookify 规则**](examples/hookify/) - Hookify 规则示例
- [**Commands 示例**](examples/commands/) - 自定义命令示例

### 项目模板

- [**基础项目模板**](templates/basic-project/) - 简单的项目起始模板
- [**高级项目模板**](templates/advanced-project/) - 包含完整配置的高级模板

## 🚀 快速开始

### 1. 安装 Claude Code

```bash
npm install -g @anthropic-ai/claude-code
```

### 2. 初始化项目

在你的项目根目录运行：

```bash
claude init
```

### 3. 配置你的第一个 Skill

```bash
mkdir -p .claude/skills/my-skill
# 参考 examples/skills/example-skill/SKILL.md 创建你的 Skill
```

### 4. 添加 Hooks（可选）

```bash
# 使用 Hookify 系统
cp examples/hookify/hookify.example.local.md .claude/
```

## 📖 学习路径

### 初学者

1. 阅读 [配置文件详解](docs/01-配置文件.md)
2. 尝试修改 settings.json 添加权限配置
3. 创建一个简单的 CLAUDE.md 文件

### 进阶用户

1. 学习 [Skills 使用指南](docs/02-Skills使用指南.md)
2. 创建针对你项目的自定义 Skill
3. 了解 [Templates 指南](docs/03-Templates指南.md) 并使用插件系统

### 高级用户

1. 深入 [Hooks 详解](docs/04-Hooks详解.md)
2. 编写自定义 Hook 脚本
3. 组合使用 Skills + Hooks + Templates
4. 查看 [完整示例](docs/05-完整示例.md) 了解企业级配置
5. 学习 [最佳实践](docs/07-最佳实践.md) 优化工作流程
6. 参考 [FAQ](docs/06-常见问题FAQ.md) 解决常见问题

## 🎯 常见使用场景

| 场景 | 推荐工具 | 参考文档 |
|------|---------|---------|
| 规范代码风格 | Skills + Hooks | [Skills](docs/02-Skills使用指南.md) + [Hooks](docs/04-Hooks详解.md) |
| 防止危险操作 | Hookify 规则 | [Hooks 详解](docs/04-Hooks详解.md#hookify-规则系统) |
| 项目初始化 | Templates | [Templates 指南](docs/03-Templates指南.md) |
| 设置权限控制 | settings.json | [配置文件](docs/01-配置文件.md#权限系统) |
| 自动化工作流 | Hooks + Commands | [Hooks 详解](docs/04-Hooks详解.md) |
| 代码审查 | Custom Commands | [Commands 示例](examples/commands/) |
| 安全检查 | Security Review | [Commands 示例](examples/commands/) |
| 性能优化 | Token 管理 | [最佳实践](docs/07-最佳实践.md#token-管理) |
| 团队协作 | 配置分层 | [最佳实践](docs/07-最佳实践.md#团队协作) |
| 故障排除 | FAQ + 调试技巧 | [常见问题 FAQ](docs/06-常见问题FAQ.md) |

## 📝 贡献

欢迎提交 Issue 和 Pull Request 来完善这份教程！

## 📄 许可

MIT License

## 🔗 相关链接

- [Claude Code 官方文档](https://github.com/anthropics/claude-code)
- [Claude API 文档](https://docs.anthropic.com)
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk)

---

**注意**: 本教程基于实际项目经验编写，所有示例均经过测试验证。如有疑问欢迎在 Issues 中讨论。
