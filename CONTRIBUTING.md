# 贡献指南

欢迎参与 Google Ads 优化引擎项目的开发！本文档将帮助您了解如何为项目做出贡献。

## 行为准则

请尊重所有参与者，保持友好和建设性的沟通。

## 如何贡献

### 1. Fork 项目

首先，在 GitHub 上 Fork 本项目到您自己的账户。

### 2. 克隆代码

```bash
git clone https://github.com/yourusername/google-ads-optimization-engine.git
cd google-ads-optimization-engine
```

### 3. 创建分支

为您的功能或修复创建一个新分支：

```bash
git checkout -b feature/your-feature-name
# 或
git checkout -b fix/your-fix-name
```

### 4. 安装依赖

```bash
pip install -e .
```

### 5. 开发和测试

- 编写代码
- 添加测试用例
- 运行测试：`pytest`
- 确保代码符合项目规范

### 6. 提交代码

```bash
git add .
git commit -m "描述您的更改"
git push origin feature/your-feature-name
```

### 7. 创建 Pull Request

在 GitHub 上创建 Pull Request，描述您的更改内容和目的。

## 代码规范

- 遵循 Python 代码规范（PEP 8）
- 使用类型注解
- 添加适当的文档字符串
- 编写单元测试

## 提交规范

请使用以下格式提交 commit：

```
<类型>: <描述>

<详细说明>
```

类型包括：
- `feat`: 新功能
- `fix`: 修复 bug
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 其他杂项

## 报告问题

如果您发现 bug 或有新功能建议，请在 GitHub Issues 中报告：

1. 检查是否已有类似的 issue
2. 使用清晰的标题和详细的描述
3. 提供复现步骤和环境信息
4. 如果可能，附上截图或代码示例

## 开发流程

1. **需求讨论**：在 Issues 中讨论新功能或改进
2. **设计方案**：确定技术方案和实现细节
3. **代码实现**：按照设计方案实现功能
4. **测试验证**：编写测试用例并验证功能
5. **代码审查**：提交 Pull Request 进行审查
6. **合并发布**：审查通过后合并到主分支

## 联系方式

- 项目主页：https://github.com/yourusername/google-ads-optimization-engine
- Issues：https://github.com/yourusername/google-ads-optimization-engine/issues

感谢您的贡献！