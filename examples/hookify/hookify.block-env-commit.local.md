---
name: block-env-commit
enabled: true
event: bash
pattern: git\s+add.*\.env
action: block
---

🚫 **禁止提交 .env 文件**

.env 文件包含敏感配置信息（API 密钥、数据库密码等），不应提交到版本控制。

**解决方案**：

1. **检查 .gitignore**
   ```bash
   echo ".env" >> .gitignore
   echo ".env.*" >> .gitignore
   ```

2. **使用环境变量模板**
   ```bash
   cp .env .env.example
   # 编辑 .env.example，移除敏感值
   git add .env.example
   ```

3. **在 README 中说明**
   ```markdown
   ## 环境配置

   1. 复制 .env.example 为 .env
   2. 填入实际的配置值
   ```

**注意**：如果已经提交了 .env 文件，需要从历史记录中移除：
```bash
git filter-branch --force --index-filter \
  'git rm --cached --ignore-unmatch .env' \
  --prune-empty --tag-name-filter cat -- --all
```
