# 基础项目模板

这是一个简单的 Claude Code 项目起始模板，适合个人项目、学习和快速原型开发。

## 📦 包含内容

- ✅ 基础 settings.json 配置
- ✅ 简单的 CLAUDE.md
- ✅ .gitignore 文件
- ✅ 清晰的目录结构

## 🚀 使用方法

### 方法 1: 复制到新项目

```bash
# 复制所有文件到你的项目
cp -r templates/basic-project/* /path/to/your/project/
cp templates/basic-project/.gitignore /path/to/your/project/

# 或者使用这个命令（包括隐藏文件）
rsync -av templates/basic-project/ /path/to/your/project/
```

### 方法 2: 在现有项目中使用

```bash
# 只复制 .claude 配置
cp -r templates/basic-project/.claude /path/to/existing/project/

# 复制 CLAUDE.md（根据需要修改）
cp templates/basic-project/CLAUDE.md /path/to/existing/project/
```

## 📝 配置说明

### settings.json

**权限配置**:
- ✅ 允许: git 命令、npm 命令、读取所有文件、编辑 src 目录
- 🚫 禁止: 删除操作、sudo 命令
- ❓ 询问: 无（宽松模式，适合个人开发）

**特点**:
- 使用 Sonnet 4.5 模型（性价比最优）
- 无插件（保持简单）
- 仅启用 context7 和 memory MCP 服务器

### CLAUDE.md

包含基本项目信息：
- 项目概述
- 技术栈
- 项目结构
- 开发命令
- 代码规范

**需要自定义的部分**:
1. 项目名称和描述
2. 技术栈列表
3. 开发命令
4. 特定的代码规范

## 🎯 适用场景

- ✅ 个人项目
- ✅ 学习和实验
- ✅ 快速原型开发
- ✅ 小型应用
- ❌ 大型团队项目（使用 advanced-project）
- ❌ 生产环境（使用 advanced-project）

## 📚 下一步

### 初学者

1. 使用这个模板开始你的第一个 Claude Code 项目
2. 阅读 [配置文件详解](../../docs/01-配置文件.md)
3. 根据需要修改 CLAUDE.md

### 进阶

当你需要更多功能时：
1. 添加 Skills: 参考 [Skills 使用指南](../../docs/02-Skills使用指南.md)
2. 添加 Hooks: 参考 [Hooks 详解](../../docs/04-Hooks详解.md)
3. 或者直接升级到 [advanced-project](../advanced-project/)

## 💡 自定义建议

### 添加权限

如果需要更多权限，编辑 `.claude/settings.json`:

```json
{
  "permissions": {
    "allow": [
      "Bash(pytest *)",           // 添加 Python 测试
      "Edit(file_path:tests/**/*)" // 允许编辑测试文件
    ]
  }
}
```

### 添加环境变量

```json
{
  "env": {
    "NODE_ENV": "development",
    "API_BASE_URL": "http://localhost:3000"
  }
}
```

## 🔗 相关资源

- [配置文件详解](../../docs/01-配置文件.md)
- [快速开始](../../README.md#快速开始)
- [最佳实践](../../docs/07-最佳实践.md)
- [常见问题 FAQ](../../docs/06-常见问题FAQ.md)

---

**提示**: 这是一个最小化模板。根据你的需求逐步添加功能，不要一开始就使用复杂配置！
