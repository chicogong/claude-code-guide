---
name: detect-sql-injection
enabled: true
event: file
conditions:
  - field: new_text
    operator: regex_match
    pattern: (SELECT|INSERT|UPDATE|DELETE).*\$\{|`.*\$\{.*\}.*FROM
action: block
---

🚫 **潜在的 SQL 注入漏洞**

检测到 SQL 查询中使用字符串模板或拼接，这可能导致 SQL 注入攻击。

**SQL 注入风险**:
- 攻击者可以执行任意 SQL 命令
- 可能导致数据泄露、篡改或删除
- 可能绕过认证和授权

**错误示例**:

```typescript
// ❌ 危险：字符串模板
const query = `SELECT * FROM users WHERE email = '${email}'`;
const result = await db.query(query);

// ❌ 危险：字符串拼接
const query = "SELECT * FROM users WHERE id = " + userId;

// ❌ 危险：模板字符串在 SQL 中
const query = `
  INSERT INTO users (name, email)
  VALUES ('${name}', '${email}')
`;
```

**攻击示例**:
```typescript
// 如果 email = "admin@test.com' OR '1'='1"
// 查询变成：
// SELECT * FROM users WHERE email = 'admin@test.com' OR '1'='1'
// 这将返回所有用户！
```

**正确做法**:

### 1. 使用参数化查询（原生 SQL）

```typescript
// ✅ 正确：PostgreSQL 参数化
const query = 'SELECT * FROM users WHERE email = $1';
const result = await db.query(query, [email]);

// ✅ 正确：MySQL 参数化
const query = 'SELECT * FROM users WHERE email = ?';
const [rows] = await db.query(query, [email]);

// ✅ 正确：多个参数
const query = `
  INSERT INTO users (name, email, age)
  VALUES ($1, $2, $3)
  RETURNING *
`;
const result = await db.query(query, [name, email, age]);
```

### 2. 使用 ORM（TypeORM）

```typescript
// ✅ 正确：TypeORM
const user = await User.findOne({
  where: { email: email }
});

// ✅ 正确：QueryBuilder
const users = await User.createQueryBuilder('user')
  .where('user.email = :email', { email })
  .getMany();

// ✅ 正确：Repository
const user = await userRepository.findOneBy({ email });
```

### 3. 使用 Prisma

```typescript
// ✅ 正确：Prisma
const user = await prisma.user.findUnique({
  where: { email: email }
});

// ✅ 正确：原生查询也是参数化的
const users = await prisma.$queryRaw`
  SELECT * FROM users WHERE email = ${email}
`;
```

### 4. 动态查询构建

```typescript
// ✅ 正确：构建动态查询
const conditions: string[] = [];
const params: any[] = [];
let paramIndex = 1;

if (email) {
  conditions.push(`email = $${paramIndex++}`);
  params.push(email);
}

if (age) {
  conditions.push(`age = $${paramIndex++}`);
  params.push(age);
}

const query = `
  SELECT * FROM users
  WHERE ${conditions.join(' AND ')}
`;
const result = await db.query(query, params);
```

**检查清单**:
- [ ] 移除所有字符串拼接的 SQL 查询
- [ ] 使用参数化查询或 ORM
- [ ] 验证和净化所有输入
- [ ] 使用最小权限的数据库账户
- [ ] 启用数据库查询日志以检测异常

**额外保护**:
1. 使用 WAF (Web Application Firewall)
2. 实施输入验证（Zod, Joi）
3. 使用预编译语句
4. 定期进行安全审计
