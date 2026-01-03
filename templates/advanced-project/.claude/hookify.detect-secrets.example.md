---
name: detect-hardcoded-secrets
enabled: true
event: file
conditions:
  - field: new_text
    operator: regex_match
    pattern: (password|secret|api[_-]?key|token)\s*[:=]\s*["'][^"']{8,}["']
action: block
---

🚫 **检测到硬编码密钥**

代码中不应包含硬编码的密码、密钥或 token。

**检测到的模式**: `password/secret/api_key/token = "..."`

**安全风险**:
- ✘ 密钥泄露到版本控制系统
- ✘ 所有有权访问代码的人都能看到密钥
- ✘ 难以轮换和撤销
- ✘ 不同环境无法使用不同密钥

**正确做法**:

### 1. 使用环境变量

```typescript
// ❌ 错误：硬编码
const apiKey = "sk-1234567890abcdef";
const dbPassword = "mySecretPassword123";

// ✅ 正确：环境变量
const apiKey = process.env.API_KEY;
const dbPassword = process.env.DB_PASSWORD;

// ✅ 更好：带验证
if (!process.env.API_KEY) {
  throw new Error('API_KEY environment variable is required');
}
const apiKey = process.env.API_KEY;
```

### 2. 使用配置文件（不提交）

```typescript
// config.local.ts (添加到 .gitignore)
export const config = {
  apiKey: process.env.API_KEY || 'fallback-for-dev',
  dbPassword: process.env.DB_PASSWORD,
};

// 使用
import { config } from './config.local';
const api = new API(config.apiKey);
```

### 3. 使用密钥管理服务

```typescript
// AWS Secrets Manager
import { SecretsManager } from '@aws-sdk/client-secrets-manager';

const secrets = new SecretsManager({ region: 'us-east-1' });
const secret = await secrets.getSecretValue({
  SecretId: 'prod/api/key'
});

// HashiCorp Vault
import vault from 'node-vault';

const vaultClient = vault({ token: process.env.VAULT_TOKEN });
const secret = await vaultClient.read('secret/data/api-key');
```

### 4. 开发环境配置

创建 `.env.example` 模板：
```bash
# .env.example
API_KEY=your-api-key-here
DB_PASSWORD=your-password-here
JWT_SECRET=your-jwt-secret-here
```

开发者本地使用：
```bash
# 复制模板
cp .env.example .env

# 填入实际值（.env 已在 .gitignore 中）
# 编辑 .env
```

**立即行动**:
1. 移除硬编码的密钥
2. 将密钥添加到环境变量或密钥管理服务
3. 更新 .gitignore 确保不提交敏感文件
4. 如果已提交，考虑轮换密钥并从 Git 历史中删除
