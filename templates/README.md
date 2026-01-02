# 项目模板

这个目录包含可用于快速启动新项目的完整模板。

## 模板列表

### basic-project（计划中）

基础项目模板，包含：
- 基础 settings.json 配置
- 简单的 CLAUDE.md
- 最小化的权限设置

**适用于**: 个人项目、学习、原型开发

### advanced-project（计划中）

高级项目模板，包含：
- 完整的 settings.json 配置
- 详细的 CLAUDE.md
- Skills 和 Hooks 示例
- CI/CD 集成示例

**适用于**: 团队项目、生产环境、企业应用

## 如何使用模板

### 方法 1: 直接复制

```bash
# 复制基础模板到新项目
cp -r templates/basic-project/* /path/to/new-project/

# 复制高级模板
cp -r templates/advanced-project/* /path/to/new-project/
```

### 方法 2: 使用 Git

```bash
# 克隆模板仓库
git clone https://github.com/chicogong/claude-code-guide

# 复制模板
cp -r claude-code-guide/templates/basic-project my-new-project
cd my-new-project

# 初始化为新的 Git 仓库
rm -rf .git
git init
```

## 创建自定义模板

1. **创建模板目录**
   ```bash
   mkdir -p templates/my-template
   ```

2. **添加配置文件**
   ```bash
   mkdir -p templates/my-template/.claude
   ```

3. **创建 settings.json**
   ```json
   {
     "model": "claude-sonnet-4-5",
     "permissions": { ... }
   }
   ```

4. **创建 CLAUDE.md**
   ```markdown
   # 项目名称

   ## 项目描述
   ...
   ```

5. **添加 README**
   ```markdown
   # 模板名称

   ## 包含内容
   - ...

   ## 使用方法
   ...
   ```

## 模板最佳实践

### 包含的内容

- ✅ .claude/settings.json
- ✅ CLAUDE.md
- ✅ README.md (模板使用说明)
- ✅ .gitignore (排除 settings.local.json)
- ✅ 示例 Skills（如适用）
- ✅ 示例 Hooks（如适用）

### 不包含的内容

- ❌ settings.local.json
- ❌ API 密钥或敏感信息
- ❌ 特定项目的代码
- ❌ node_modules 或其他依赖

## 分享你的模板

1. **Fork 这个仓库**
2. **在 templates/ 目录添加你的模板**
3. **更新这个 README**
4. **提交 Pull Request**

## 相关资源

- [Templates 指南](../docs/03-Templates指南.md)
- [配置文件详解](../docs/01-配置文件.md)
- [最佳实践](../docs/07-最佳实践.md)
