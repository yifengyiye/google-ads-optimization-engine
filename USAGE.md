# 使用指南

本指南将帮助您快速上手 Google Ads 优化引擎。

## 安装

### 方法一：从源码安装

```bash
git clone https://github.com/yourusername/google-ads-optimization-engine.git
cd google-ads-optimization-engine
pip install -e .
```

### 方法二：直接安装（未来支持）

```bash
pip install google-ads-optimization-engine
```

## 快速开始

### 1. 运行演示

```bash
python scripts/run_engine_demo.py
```

这将运行一个简单的演示，展示引擎如何分析广告数据并给出优化建议。

### 2. 生成测试数据

```bash
python scripts/generate_test_cases.py
```

这将生成8个典型的广告场景测试数据，保存为 `test_cases.json`。

### 3. 分析测试数据

```bash
python scripts/analyze_test_cases.py
```

这将分析测试数据并显示详细的优化建议。

### 4. 启动 API 服务

```bash
python app/main.py
```

服务将在 http://localhost:8000 启动。您可以通过以下地址访问：
- API 文档：http://localhost:8000/docs
- 健康检查：http://localhost:8000/health
- 规则列表：http://localhost:8000/rules

## API 使用示例

### 批量分析广告数据

```bash
curl -X POST "http://localhost:8000/analyze" -H "Content-Type: application/json" -d '{
  "account_id": "123-456-7890",
  "analysis_date": "2026-04-08",
  "target_cpa": 100.0,
  "target_roas": 3.0,
  "records": [
    {
      "date": "2026-04-08",
      "account_id": "123-456-7890",
      "campaign_id": "c001",
      "ad_group_id": "ag001",
      "ad_id": "a001",
      "campaign_name": "Search Campaign",
      "ad_group_name": "High Value Keywords",
      "ad_name": "Ad Variant A",
      "campaign_type": "SEARCH",
      "objective": "SALES",
      "spend": 100.0,
      "impressions": 5000,
      "clicks": 40,
      "conversions": 2,
      "conversion_value": 300.0,
      "quality_score": 4,
      "days_running": 7
    }
  ]
}'
```

### 获取规则列表

```bash
curl "http://localhost:8000/rules"
```

### 健康检查

```bash
curl "http://localhost:8000/health"
```

## 规则配置

### 查看规则文件

规则配置文件位于 `app/rules/google_ads_rules.yaml`。

### 自定义规则

您可以通过修改 YAML 文件来自定义规则：

```yaml
- id: my_custom_rule
  name: custom_roas_rule
  enabled: true
  level: campaign
  campaign_type: SEARCH
  objective: SALES
  category: conversion
  severity: medium
  action_type: OPTIMIZE
  conditions:
    - field: roas
      operator: lt
      value: 2.0
    - field: spend
      operator: gte
      value: 100
  recommendation: "自定义规则：ROAS 低于 2.0，建议优化"
  rationale: "ROAS 偏低，需要优化广告投放"
  priority_score: 80
  tags: ["custom", "roas", "optimize"]
```

## 数据格式

### 输入数据格式

输入数据需要包含以下核心字段：
- `date`: 日期
- `account_id`: 账户ID
- `campaign_id`: 广告系列ID
- `ad_group_id`: 广告组ID
- `ad_id`: 广告ID
- `campaign_name`: 广告系列名称
- `ad_group_name`: 广告组名称
- `ad_name`: 广告名称
- `campaign_type`: 广告类型（SEARCH/SHOPPING/DISPLAY/VIDEO/PERFORMANCE_MAX）
- `objective`: 投放目标（SALES/LEADS/TRAFFIC/AWARENESS/CONSIDERATION/APP_PROMOTION）
- `spend`: 花费
- `impressions`: 曝光量
- `clicks`: 点击量
- `conversions`: 转化量
- `conversion_value`: 转化价值

### 输出数据格式

输出包含：
- `record_id`: 记录ID
- `risk_level`: 风险等级（high/medium/low/none）
- `primary_action`: 主要动作（PAUSE/OPTIMIZE/SCALE/OBSERVE等）
- `diagnosis_summary`: 诊断摘要
- `matched_rules`: 匹配的规则列表
- `metrics`: 计算的指标
- `secondary_actions`: 次要建议

## 高级用法

### 集成到现有系统

您可以将优化引擎集成到现有的广告管理系统中：

```python
from app.services.recommendation_service import RecommendationService
from app.schemas.input_models import GoogleAdsRecord

# 创建服务实例
service = RecommendationService()

# 准备广告数据
record = GoogleAdsRecord(
    date="2026-04-08",
    account_id="123-456-7890",
    campaign_id="c001",
    ad_group_id="ag001",
    ad_id="a001",
    campaign_name="My Campaign",
    ad_group_name="My Ad Group",
    ad_name="My Ad",
    campaign_type="SEARCH",
    objective="SALES",
    spend=100.0,
    impressions=1000,
    clicks=50,
    conversions=5,
    conversion_value=300.0,
    days_running=7
)

# 分析广告
result = service.analyze_record(record)

# 获取优化建议
print(f"主要动作: {result.primary_action}")
print(f"诊断摘要: {result.diagnosis_summary}")
```

### 批量处理

```python
# 批量分析
results = service.analyze_batch(records)

# 处理结果
for result in results:
    print(f"广告: {result.record_id}, 风险: {result.risk_level}, 动作: {result.primary_action}")
```

## 常见问题

### Q: 如何添加新的优化规则？
A: 编辑 `app/rules/google_ads_rules.yaml` 文件，按照现有格式添加新规则。

### Q: 如何调整规则的优先级？
A: 修改规则的 `priority_score` 字段，数值越大优先级越高。

### Q: 如何禁用特定规则？
A: 将规则的 `enabled` 字段设置为 `false`。

### Q: 支持哪些广告类型？
A: 支持 SEARCH、SHOPPING、DISPLAY、VIDEO、PERFORMANCE_MAX。

### Q: 是否支持实时数据？
A: 当前版本支持批量分析，未来版本将支持实时数据流。

## 性能优化

- 对于大量数据，建议分批处理
- 使用适当的样本量阈值来避免过度分析
- 定期更新规则配置以适应市场变化

## 故障排除

### 规则不匹配
- 检查广告数据是否符合规则条件
- 验证指标计算是否正确
- 查看规则的 `enabled` 状态

### API 连接问题
- 检查服务是否正常运行
- 验证请求格式是否正确
- 查看日志文件了解详细错误

### 性能问题
- 减少单次请求的数据量
- 优化规则条件的复杂度
- 考虑使用缓存机制

## 支持

如有任何问题，请访问：
- GitHub Issues: https://github.com/yourusername/google-ads-optimization-engine/issues
- 项目文档: https://github.com/yourusername/google-ads-optimization-engine/wiki