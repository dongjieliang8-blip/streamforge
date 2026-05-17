# StreamForge — Multi-Agent Real-Time Stream Processing Pipeline Builder

[English](#english) | [中文](#chinese)

---

<a name="english"></a>
## English

**StreamForge** is a multi-agent AI pipeline that orchestrates 5 specialized agents to design, generate, optimize, harden, and monitor real-time stream processing pipelines through structured long-chain reasoning.

```
Designer -> Generator -> Optimizer -> Resilience -> Monitor
    |           |            |            |            |
    v           v            v            v            v
  Design     Generate     Optimize     Add          Create
  Topology   Flink/Spark  Throughput   Fault        Dashboards
  & Schema   Streaming    & Latency   Tolerance    & Alerts
             Code         Config      & DLQ        & SLA
```

### Architecture

| Agent | Role | Input | Output |
|-------|------|-------|--------|
| **Designer** | Designs stream processing topology — sources, operators, sinks, windowing, schemas | User requirements | Complete topology JSON with data flow |
| **Generator** | Generates production-ready Flink/Spark Streaming/Kafka Streams code | Topology design | Compilable source files + build config |
| **Optimizer** | Optimizes for throughput, latency, backpressure, state management | Generated code | Optimized code + performance baseline |
| **Resilience** | Adds fault tolerance, exactly-once semantics, DLQs, circuit breakers | Optimized code | Hardened code + resilience config |
| **Monitor** | Creates Grafana dashboards, Prometheus alerts, SLA tracking, runbooks | Complete pipeline | Monitoring configs + operational runbook |

### Key Features

- **5-Agent Pipeline**: Each agent specializes in one aspect of stream processing, from design to monitoring
- **Framework Agnostic**: Generates code for Apache Flink, Spark Structured Streaming, or Kafka Streams
- **Production-Ready Output**: Complete, compilable code with build files, not pseudocode
- **Performance Optimized**: Throughput/latency tuning with concrete performance baselines
- **Fault-Tolerant by Design**: Exactly-once semantics, DLQ routing, circuit breakers
- **Monitoring-Complete**: Grafana dashboards, Prometheus alerts, SLA definitions, and operational runbooks
- **Long-chain Reasoning**: 5-stage reasoning chain where each agent builds on the previous output

### Quick Start

```bash
# Clone
git clone https://github.com/dongjieliang8-blip/streamforge.git
cd streamforge

# Install
pip install -r requirements.txt

# Configure (get your key at https://100t.xiaomimimo.com)
cp .env.example .env
# Edit .env: set MIMO_API_KEY=tp-xxx

# Run full pipeline with sample requirements
python main.py --requirements demo/sample_requirements.txt --save-code

# Run with custom requirements
python main.py --requirements my_requirements.txt --framework spark_streaming --save-code

# Run with inline requirements
python main.py --requirements "Design a real-time fraud detection pipeline with Kafka source and Elasticsearch sink" --save-code
```

### Supported Frameworks

| Framework | Language | Best For |
|-----------|----------|----------|
| Apache Flink | Java/Scala | Large-scale, stateful, exactly-once processing |
| Spark Structured Streaming | Scala/Python | Batch + streaming unification, ML integration |
| Kafka Streams | Java | Lightweight, library-based, Kafka-native processing |

### Demo Output

```
============================================================
StreamForge: Multi-Agent Stream Processing Pipeline Builder
============================================================
Framework: flink
Requirements: demo/sample_requirements.txt

[1/5] Designer Agent: Designing stream processing topology...
╭──────────────────────────────────────────╮
│ STAGE 1/5: Designer Agent -- designing   │
│ stream topology                          │
╰──────────────────────────────────────────╯
┌─────────── Topology Design ─────────────┐
│ Component      │ Count                   │
│ Sources        │ 3                       │
│ Operators      │ 8                       │
│ Sinks          │ 6                       │
│ Schemas        │ 4                       │
└──────────────────────────────────────────┘

[2/5] Generator Agent: generating processing code...
... (Stages 3-5) ...

StreamForge Pipeline Complete
Time: 45.2s
Errors: 0
```

### Project Structure

```
streamforge/
├── main.py                          # Pipeline entry point
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment variable template
├── src/
│   ├── __init__.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── designer.py              # Topology design agent
│   │   ├── generator.py             # Code generation agent
│   │   ├── optimizer.py             # Performance optimization agent
│   │   ├── resilience.py            # Fault tolerance agent
│   │   └── monitor.py               # Monitoring & alerting agent
│   ├── core/
│   │   ├── __init__.py
│   │   ├── pipeline.py              # 5-agent pipeline orchestrator
│   │   └── llm_client.py            # Mimo API client
│   └── utils/
│       ├── __init__.py
│       └── stream_utils.py          # Stream processing utilities
├── tests/
│   └── test_pipeline.py             # Module smoke tests
├── demo/
│   └── sample_requirements.txt      # Sample e-commerce streaming requirements
└── README.md
```

### Token Consumption

A full pipeline run consumes approximately 200-500万 tokens across all 5 agents, depending on requirements complexity and target framework.

---

<a name="chinese"></a>
## 中文

**StreamForge** 是一个多 Agent 协作的 AI 实时流处理流水线构建器，通过 5 个角色分工明确的 Agent 实现流处理拓扑设计→代码生成→性能优化→容错加固→监控告警的完整自动化闭环。

### 架构

```
Designer（设计师） → Generator（生成器） → Optimizer（优化器） → Resilience（韧性） → Monitor（监控）
      │                    │                    │                    │                    │
      v                    v                    v                    v                    v
   设计拓扑            生成代码              优化性能             添加容错            创建监控
   数据源/Sink        Flink/Spark           吞吐量/延迟          正确语义/DLQ        仪表盘/告警
   窗口/Schema        Kafka Streams        背压处理/状态管理     熔断器/数据质量     SLA/运维手册
```

### Agent 职责

| Agent | 核心能力 |
|-------|---------|
| **Designer** | 分析需求设计完整流处理拓扑：数据源、算子、Sink、窗口策略、Schema定义 |
| **Generator** | 根据拓扑设计生成可编译的 Flink/Spark Streaming/Kafka Streams 代码 |
| **Optimizer** | 优化吞吐量、延迟、背压处理、状态管理，输出性能基线 |
| **Resilience** | 添加容错、Exactly-Once语义、死信队列、熔断器、数据质量防护 |
| **Monitor** | 生成 Grafana 仪表盘、Prometheus 告警规则、SLA 定义、运维手册 |

### 核心亮点

- **5-Agent 流水线**：每个 Agent 专注于流处理的一个方面，从设计到监控
- **框架无关**：支持 Apache Flink、Spark Structured Streaming、Kafka Streams
- **生产级输出**：完整的可编译代码，包含构建文件，非伪代码
- **性能优化**：包含具体的吞吐量/延迟基线和优化建议
- **容错设计**：Exactly-Once 语义、死信队列路由、熔断器
- **监控完备**：Grafana 仪表盘、Prometheus 告警、SLA 定义和运维手册

### 快速开始

```bash
git clone https://github.com/dongjieliang8-blip/streamforge.git
cd streamforge
pip install -r requirements.txt
cp .env.example .env
# 编辑 .env 填入 MIMO_API_KEY=tp-xxx
python main.py --requirements demo/sample_requirements.txt --save-code
```

### 技术栈

- **LLM**: Mimo API（兼容 OpenAI SDK）
- **语言**: Python 3.10+
- **目标框架**: Apache Flink / Spark Structured Streaming / Kafka Streams
- **Token 消耗**: 完整流水线运行约消耗 200-500 万 Token

---

## License

MIT
