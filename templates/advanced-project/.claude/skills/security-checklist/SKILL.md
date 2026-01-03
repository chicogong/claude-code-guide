---
name: security-checklist
description: 安全检查清单，涵盖 OWASP Top 10 和常见安全漏洞
version: 1.0.0
tags: [security, owasp, validation]
---

# 安全检查 Skill

本 Skill 定义了代码安全检查的标准和最佳实践。

## OWASP Top 10 检查

### 1. SQL 注入防护

```typescript
// ❌ 错误：字符串拼接
const query = `SELECT * FROM users WHERE email = '${email}'`;

// ✅ 正确：参数化查询
const query = 'SELECT * FROM users WHERE email = $1';
const result = await db.query(query, [email]);

// ✅ 正确：使用 ORM
const user = await User.findOne({ where: { email } });
```

### 2. XSS 防护

```typescript
// ❌ 错误：使用 innerHTML
element.innerHTML = userInput;

// ✅ 正确：使用 textContent
element.textContent = userInput;

// ✅ React 中正确做法（自动转义）
<div>{userInput}</div>

// ⚠️ 谨慎使用 dangerouslySetInnerHTML
<div dangerouslySetInnerHTML={{ __html: sanitize(userInput) }} />
```

### 3. 认证和会话管理

```typescript
// ✅ 密码哈希
import bcrypt from 'bcrypt';

const hashedPassword = await bcrypt.hash(password, 12);

// ✅ JWT 令牌
const token = jwt.sign(
  { userId: user.id, role: user.role },
  process.env.JWT_SECRET!,
  { expiresIn: '7d' }
);

// ✅ 验证令牌
const decoded = jwt.verify(token, process.env.JWT_SECRET!);
```

### 4. 访问控制

```typescript
// ✅ 检查权限
function requireRole(role: string) {
  return (req: Request, res: Response, next: NextFunction) => {
    if (req.user?.role !== role) {
      throw new AppError(403, 'FORBIDDEN', 'Insufficient permissions');
    }
    next();
  };
}

// 使用
router.delete('/users/:id', requireRole('admin'), deleteUser);
```

### 5. 安全配置

```typescript
// ✅ 使用 helmet
import helmet from 'helmet';
app.use(helmet());

// ✅ CORS 配置
app.use(cors({
  origin: process.env.ALLOWED_ORIGINS?.split(','),
  credentials: true
}));

// ✅ 速率限制
import rateLimit from 'express-rate-limit';
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15分钟
  max: 100 // 最多100个请求
});
app.use('/api/', limiter);
```

## 输入验证

### 使用 Zod 验证

```typescript
import { z } from 'zod';

const userSchema = z.object({
  email: z.string().email(),
  password: z.string().min(8).max(100),
  age: z.number().min(0).max(120).optional()
});

// 验证
const result = userSchema.safeParse(input);
if (!result.success) {
  throw new ValidationError(result.error);
}
```

### 文件上传验证

```typescript
// ✅ 验证文件类型和大小
const allowedTypes = ['image/jpeg', 'image/png', 'image/gif'];
const maxSize = 5 * 1024 * 1024; // 5MB

if (!allowedTypes.includes(file.mimetype)) {
  throw new AppError(400, 'INVALID_FILE_TYPE', 'Invalid file type');
}

if (file.size > maxSize) {
  throw new AppError(400, 'FILE_TOO_LARGE', 'File too large');
}
```

## 敏感信息处理

### 环境变量

```typescript
// ❌ 错误：硬编码
const apiKey = 'sk-1234567890';

// ✅ 正确：使用环境变量
const apiKey = process.env.API_KEY;
if (!apiKey) {
  throw new Error('API_KEY is required');
}
```

### 日志安全

```typescript
// ❌ 错误：记录敏感信息
logger.info('User login', { email, password });

// ✅ 正确：脱敏处理
logger.info('User login', {
  email: maskEmail(email),
  userId: user.id
});
```

## 常见漏洞检查

### 1. 路径遍历

```typescript
// ❌ 错误：未验证路径
const file = fs.readFileSync(req.query.filename);

// ✅ 正确：验证和规范化路径
const filename = path.basename(req.query.filename);
const safePath = path.join(UPLOAD_DIR, filename);
if (!safePath.startsWith(UPLOAD_DIR)) {
  throw new AppError(400, 'INVALID_PATH', 'Invalid file path');
}
```

### 2. 命令注入

```typescript
// ❌ 错误：直接执行用户输入
exec(`ping ${userInput}`);

// ✅ 正确：使用参数化
execFile('ping', [userInput]);
```

### 3. 不安全的反序列化

```typescript
// ❌ 错误：直接反序列化不可信数据
const obj = JSON.parse(userInput);

// ✅ 正确：验证后反序列化
const schema = z.object({ /* ... */ });
const validated = schema.parse(JSON.parse(userInput));
```

## 安全检查清单

代码审查时检查：

- [ ] 无 SQL 注入风险（使用参数化查询）
- [ ] 无 XSS 漏洞（正确转义输出）
- [ ] 密码正确哈希（bcrypt cost >= 12）
- [ ] JWT 令牌有过期时间
- [ ] 实施了权限检查
- [ ] 所有输入都经过验证
- [ ] 无硬编码密钥
- [ ] 敏感数据不记录到日志
- [ ] 文件上传有类型和大小限制
- [ ] 实施了速率限制
- [ ] 使用 HTTPS（生产环境）
- [ ] 设置了安全 HTTP headers
- [ ] CORS 配置正确
- [ ] 错误信息不泄露敏感信息

## 安全依赖

推荐使用的安全库：

- `helmet` - 安全 HTTP headers
- `bcrypt` - 密码哈希
- `jsonwebtoken` - JWT 令牌
- `zod` - 输入验证
- `express-rate-limit` - 速率限制
- `cors` - CORS 控制
- `dompurify` - HTML 净化（前端）
