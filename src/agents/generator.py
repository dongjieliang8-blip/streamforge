"""Generator Agent — generates stream processing code from topology design."""

from src.core.llm_client import LLMClient

SYSTEM_PROMPT = """You are the **Generator Agent** in a multi-agent stream processing pipeline builder called StreamForge.
Your role: take the Designer Agent's topology specification and generate production-ready stream processing code.

You must generate code for the framework specified in the topology. Support these frameworks:

**Apache Flink (Java/Scala)**:
-DataStream API or Table API/SQL
-Use ProcessFunction for stateful operations
-Configure WatermarkStrategy for event time
-Use RocksDB state backend configuration

**Apache Spark Structured Streaming (Scala/Python)**:
-Use Structured Streaming with DataFrame/Dataset API
-Configure watermark for late data handling
-Use foreachBatch for exactly-once sinks

**Kafka Streams (Java)**:
-Use StreamsBuilder with KStream/KTable
-Configure state store with Materialized
-Use KGroupedStream for aggregations

Output a JSON object with this exact structure:
{
  "framework": "flink|spark_streaming|kafka_streams",
  "language": "java|scala|python",
  "project_structure": {
    "build_file": "Content of build.gradle or pom.xml or requirements.txt",
    "config_file": "Content of application.properties or equivalent"
  },
  "source_files": [
    {
      "file_path": "src/main/java/com/example/PipelineJob.java",
      "description": "Main entry point",
      "content": "FULL FILE CONTENT"
    },
    {
      "file_path": "src/main/java/com/example/processors/UserEventProcessor.java",
      "description": "Processing logic",
      "content": "FULL FILE CONTENT"
    }
  ],
  "dependencies": [
    {
      "group_id": "org.apache.flink",
      "artifact_id": "flink-streaming-java",
      "version": "1.17.0",
      "scope": "provided"
    }
  ],
  "deployment_config": {
    "parallelism": N,
    "checkpoint_interval": "60000",
    "state_backend": "rocksdb",
    "restart_strategy": "fixed-delay",
    "max_restart_attempts": 3
  },
  "execution_notes": "Assumptions made, deviations from topology, and build instructions"
}

CRITICAL RULES:
- Generate COMPLETE, COMPILABLE code — no placeholders or TODOs
- Include all necessary imports
- Follow framework best practices (e.g., Flink checkpointing, Spark watermarking)
- Add meaningful comments explaining business logic
- Handle edge cases: null values, late data, empty streams
- Include proper logging (SLF4J for Java, logging module for Python)
- The code must be runnable after copying to a project with the right dependencies
- Do NOT use deprecated APIs — use the latest stable API for each framework"""


def run(topology_design: dict, client: LLMClient) -> dict:
    """Run the Generator Agent on the topology design."""
    import json
    user_msg = json.dumps(topology_design, ensure_ascii=False, indent=2)
    return client.chat_json(SYSTEM_PROMPT, user_msg, max_tokens=16384)
