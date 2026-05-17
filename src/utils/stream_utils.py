"""Shared utilities for stream processing configuration analysis."""

import json
from pathlib import Path


FRAMEWORK_KEYWORDS = {
    "flink": ["flink", "datastream", "table api", "processfunction", "watermarkstrategy", "rocksdb"],
    "spark_streaming": ["spark", "structured streaming", "sparksession", "foreachbatch", "watermark"],
    "kafka_streams": ["kafka streams", "streamsbuilder", "kstream", "ktable", "materialized"],
}


def detect_framework(requirements_text: str) -> str:
    """Detect the most likely target framework from requirements text."""
    text_lower = requirements_text.lower()
    scores = {}
    for framework, keywords in FRAMEWORK_KEYWORDS.items():
        scores[framework] = sum(1 for kw in keywords if kw in text_lower)
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "flink"


def extract_sources(requirements_text: str) -> list[dict]:
    """Extract data source specifications from requirements text."""
    sources = []
    text_lower = requirements_text.lower()

    # Simple keyword-based extraction
    kafka_count = text_lower.count("kafka")
    kinesis_count = text_lower.count("kinesis")
    cdc_count = text_lower.count("cdc")
    file_count = text_lower.count("file")

    for i in range(kafka_count):
        sources.append({"type": "kafka", "index": i})
    for i in range(kinesis_count):
        sources.append({"type": "kinesis", "index": i})
    for i in range(cdc_count):
        sources.append({"type": "cdc", "index": i})
    for i in range(file_count):
        sources.append({"type": "file", "index": i})

    return sources


def validate_requirements(requirements_text: str) -> list[str]:
    """Validate that requirements text contains necessary information."""
    warnings = []
    text_lower = requirements_text.lower()

    if "source" not in text_lower and "kafka" not in text_lower:
        warnings.append("No data sources specified. Consider adding Kafka/Kinesis/CDC sources.")

    if "sink" not in text_lower and "output" not in text_lower:
        warnings.append("No data sinks specified. Consider adding output destinations.")

    if "latency" not in text_lower and "throughput" not in text_lower:
        warnings.append("No performance requirements specified. Consider adding latency/throughput targets.")

    if "exactly" not in text_lower and "at least" not in text_lower:
        warnings.append("No delivery semantics specified. Consider specifying exactly-once or at-least-once.")

    return warnings


def estimate_complexity(requirements_text: str) -> str:
    """Estimate pipeline complexity from requirements text."""
    word_count = len(requirements_text.split())
    source_count = len(extract_sources(requirements_text))
    text_lower = requirements_text.lower()

    complexity_score = 0
    complexity_score += source_count * 2
    complexity_score += word_count // 50

    if "window" in text_lower:
        complexity_score += 2
    if "join" in text_lower:
        complexity_score += 3
    if "state" in text_lower:
        complexity_score += 2
    if "exactly" in text_lower:
        complexity_score += 2
    if "anomal" in text_lower or "fraud" in text_lower:
        complexity_score += 3
    if "dashboard" in text_lower or "monitor" in text_lower:
        complexity_score += 1

    if complexity_score >= 15:
        return "high"
    elif complexity_score >= 8:
        return "medium"
    else:
        return "low"
