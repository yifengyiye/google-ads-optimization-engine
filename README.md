# Google Ads 广告优化引擎

一个基于规则的 Google Ads 广告诊断与优化建议引擎，将60+条优化策略程序化，形成稳定、可复用的决策系统。

## 项目特点

- **规则可配置**：通过 YAML 文件管理规则，无需修改代码
- **结果可解释**：每条建议都包含详细的诊断理由
- **系统可扩展**：支持多种广告类型和优化场景
- **易于部署**：提供 RESTful API 和命令行工具

## 核心功能

1. **数据输入**：支持 CSV/Excel/JSON 格式的广告数据
2. **指标计算**：自动计算 CTR、CPA、ROAS 等核心指标
3. **规则匹配**：基于 YAML 配置的规则引擎
4. **建议生成**：提供优先级排序的优化建议
5. **报告输出**：生成人类可读的诊断报告

## 技术栈

- Python 3.11+
- FastAPI
- Pydantic v2
- YAML
- pandas

## 快速开始

### 安装

```bash
pip install -e .
```

### 运行演示

```bash
python scripts/run_engine_demo.py
```

### 生成测试数据

```bash
python scripts/generate_test_cases.py
```

### 启动 API 服务

## API 接口

### 批量分析接口

```bash
POST /analyze
```

**请求示例**：

```json
{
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
}
```

### 规则列表接口

```bash
GET /rules
```

### 健康检查接口

```bash
GET /health
```

## 规则配置

规则配置文件位于 `app/rules/google_ads_rules.yaml`，包含60+条优化策略，涵盖：

- **Sales 销售类**：ROAS优化、CPA控制、Shopping Feed优化等
- **Leads 线索类**：表单优化、CPL控制、线索质量提升等
- **Traffic 流量类**：CTR优化、预算管理、关键词优化等
- **Awareness 认知类**：品牌曝光、负反馈控制等
- **Consideration 考虑类**：视频完播率、互动率提升等
- **App Promotion 应用推广类**：安装率优化、CPI控制等

## 项目结构

```
google_ads_optimization_engine/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI 入口
│   ├── config.py               # 配置管理
│   ├── schemas/                # 数据模型
│   │   ├── __init__.py
│   │   ├── input_models.py     # 输入数据模型
│   │   ├── output_models.py    # 输出数据模型
│   │   └── rule_models.py      # 规则配置模型
│   ├── services/               # 核心服务
│   │   ├── metric_service.py         # 指标计算
│   │   ├── rule_engine.py            # 规则引擎
│   │   └── recommendation_service.py # 建议生成
│   └── rules/                  # 规则配置
│       ├── google_ads_rules.yaml     # 规则文件
│       └── rule_loader.py            # 规则加载器
├── scripts/                    # 脚本工具
│   ├── generate_test_cases.py      # 生成测试用例
│   ├── run_engine_demo.py          # 演示脚本
│   └── analyze_test_cases.py       # 测试数据分析
├── tests/                      # 测试文件
│   └── test_metrics.py         # 指标计算测试
├── pyproject.toml              # 项目配置
├── README.md                   # 项目说明
├── LICENSE                     # 开源协议
└── .gitignore                  # Git忽略文件
```

## 贡献指南

欢迎提交 Issue 和 Pull Request！请确保：

1. 提交前运行测试：`pytest`
2. 代码遵循项目规范
3. 添加适当的文档和测试

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 联系方式

- 项目主页：[https://github.com/yifengyiye/google-ads-optimization-engine](https://github.com/yourusername/google-ads-optimization-engine)
- Issues：[https://github.com/yi'feng'yi'y/google-ads-optimization-engine/issues](https://github.com/yourusername/google-ads-optimization-engine/issues)

***

**注意**：本项目仅提供优化建议，不会自动修改广告设置。请在应用建议前仔细评估。
