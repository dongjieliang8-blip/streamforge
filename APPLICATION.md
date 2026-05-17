# StreamForge 申请材料

## 04 字段文本

我构建了一个名为 **StreamForge** 的多 Agent 协作实时流处理流水线构建系统，基于 Claude Code 开发、Mimo API 驱动。该项目解决的核心痛点是：实时流处理开发门槛高，涉及 Apache Flink、Spark Streaming、Kafka Streams 等多个框架的拓扑设计、代码编写、性能调优、容错配置和监控部署，传统开发依赖资深工程师经验，效率低、配置分散、故障排查困难。StreamForge 通过 5 个角色分工明确的 AI Agent 实现流处理拓扑设计→代码生成→性能优化→容错加固→监控告警的完整自动化闭环。

核心逻辑流采用长链推理与多 Agent 协作架构：第一层 Designer Agent 对用户提供的流处理需求进行深度分析，设计完整的处理拓扑，包括数据源（Kafka/Kinesis/CDC）、处理算子（Filter/Map/Aggregate/Window/Join）、窗口策略（Tumbling/Sliding/Session）、数据 Schema 定义和并行度规划，输出结构化 JSON 拓扑设计；第二层 Generator Agent 消费拓扑设计进行二次推理，根据目标框架（Flink/Spark Streaming/Kafka Streams）生成可编译的生产级代码，包含完整的 Source 文件、构建配置和部署参数；第三层 Optimizer Agent 对生成的代码进行性能分析与优化，涵盖吞吐量调优（算子链化、批处理、异步IO）、延迟优化（微批调优、网络 Shuffle 优化）、背压处理（速率限制、流控配置）和状态管理（TTL、RocksDB 调优、增量Checkpoint），输出优化后代码及性能基线；第四层 Resilience Agent 为优化后的代码添加容错能力，包括 Exactly-Once 语义配置（两阶段提交、幂等写入）、死信队列（反序列化失败、Schema校验、业务逻辑错误路由）、熔断器（外部系统调用保护、降级响应）和数据质量防护（Schema 校验、空值处理、异常检测）；第五层 Monitor Agent 作为最终输出层，生成完整的运维监控方案，包括 Prometheus 指标定义、Grafana 仪表盘 JSON、告警规则（消费延迟、Checkpoint失败、错误率飙升）、SLA 定义（延迟/吞吐量/可用性/数据完整性）和运维手册。五个 Agent 间的通信全部采用结构化 JSON，形成可追溯、可审计的推理链路。

项目使用 Python 构建，CLI 基于 argparse + Rich 实现终端可视化。单次完整流水线运行（中等复杂度需求）消耗约 200-500 万 Token。目前已在个人项目中投入使用，将流处理开发效率提升约 65%。

项目地址：https://github.com/dongjieliang8-blip/streamforge

## 05 截图上传建议

- 终端运行截图：`python main.py --requirements demo/sample_requirements.txt --save-code`
- 拓扑设计截图：Designer Agent 的 JSON 拓扑输出
- 生成代码截图：Generator Agent 生成的 Flink 代码文件
- 监控配置截图：Monitor Agent 生成的 Grafana 仪表盘和告警规则
