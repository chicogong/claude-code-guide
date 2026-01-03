---
name: block-env-commit
enabled: true
event: bash
pattern: git\s+add.*\.env
action: block
---

🚫 **禁止提交 .env 文件**

.env 文件包含敏感配置信息（API 密钥、数据库密码等），不应提交到版本控制。

**解决方案**:

1. **确保 .gitignore 包含 .env**
   ```bash
   echo ".env" >> .gitignore
   echo ".env.*" >> .gitignore
   echo "!.env.example" >> .gitignore
   ```

2. **使用 .env.example 作为模板**
   ```bash
   cp .env .env.example
   # 编辑 .env.example，移除所有敏感值
   git add .env.example
   ```

3. **在 README 中说明**
   ```markdown
   ## 环境配置

   1. 复制 `.env.example` 为 `.env`
   2. 填入实际的配置值
   3. 不要提交 `.env` 文件
   ```

**如果已经提交了 .env**:

```bash
# 从 Git 历史中移除（谨慎使用）
git filter-branch --force --index-filter \
  'git rm --cached --ignore-unmatch .env' \
  --prune-empty --tag-name-filter cat -- --all

# 强制推送（需要团队协调）
git push origin --force --all
```

**预防措施**:
- ✅ 使用 git-secrets 工具
- ✅ 配置预提交钩子
- ✅ 使用密钥管理服务（AWS Secrets Manager, HashiCorp Vault）
