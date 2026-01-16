# DataLoom

A Dagster-based framework for LLM SFT data production with lineage tracking.

---

## Quick Start

```bash
# Install
pip install -e .

# Initialize database
python scripts/init_db.py

# Start Dagster
dagster dev
```

## Features

- Record-level data lineage tracking
- DuckDB storage with automatic schema evolution
- Pipeline templates for team collaboration
- Dagster UI integration

## Documentation

- [Quick Start](QUICKSTART.md)
- [Development Guide](DEVELOPMENT.md)

---

# DataLoom (中文)

基于 Dagster 的大模型 SFT 数据生产框架，支持数据血缘追踪。

## 快速开始

```bash
# 安装
pip install -e .

# 初始化数据库
python scripts/init_db.py

# 启动 Dagster
dagster dev
```

## 特性

- 记录级数据血缘追踪
- DuckDB 自动存储
- Pipeline 模板
- Dagster UI 集成
