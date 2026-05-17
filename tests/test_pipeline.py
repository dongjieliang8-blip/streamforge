"""Basic smoke tests for StreamForge modules."""

import tempfile
import os
from pathlib import Path


def test_llm_config_from_env():
    from src.core.llm_client import LLMConfig

    config = LLMConfig.from_env()
    assert "mimo" in config.base_url or "xiaomimimo" in config.base_url
    assert config.model == "mimo-v2.5"


def test_llm_config_custom():
    from src.core.llm_client import LLMConfig

    config = LLMConfig(api_key="test-key", base_url="https://test.com/v1", model="test-model")
    assert config.api_key == "test-key"
    assert config.base_url == "https://test.com/v1"
    assert config.model == "test-model"


def test_designer_agent_has_prompt():
    from src.agents import designer
    assert designer.SYSTEM_PROMPT
    assert "Designer Agent" in designer.SYSTEM_PROMPT
    assert "topology" in designer.SYSTEM_PROMPT.lower()


def test_generator_agent_has_prompt():
    from src.agents import generator
    assert generator.SYSTEM_PROMPT
    assert "Generator Agent" in generator.SYSTEM_PROMPT
    assert "flink" in generator.SYSTEM_PROMPT.lower()


def test_optimizer_agent_has_prompt():
    from src.agents import optimizer
    assert optimizer.SYSTEM_PROMPT
    assert "Optimizer Agent" in optimizer.SYSTEM_PROMPT
    assert "throughput" in optimizer.SYSTEM_PROMPT.lower()


def test_resilience_agent_has_prompt():
    from src.agents import resilience
    assert resilience.SYSTEM_PROMPT
    assert "Resilience Agent" in resilience.SYSTEM_PROMPT
    assert "fault tolerance" in resilience.SYSTEM_PROMPT.lower()


def test_monitor_agent_has_prompt():
    from src.agents import monitor
    assert monitor.SYSTEM_PROMPT
    assert "Monitor Agent" in monitor.SYSTEM_PROMPT
    assert "dashboard" in monitor.SYSTEM_PROMPT.lower()


def test_pipeline_imports():
    from src.core.pipeline import StreamForgePipeline
    from src.agents import designer, generator, optimizer, resilience, monitor
    assert StreamForgePipeline is not None
    assert designer.SYSTEM_PROMPT
    assert generator.SYSTEM_PROMPT
    assert optimizer.SYSTEM_PROMPT
    assert resilience.SYSTEM_PROMPT
    assert monitor.SYSTEM_PROMPT


def test_pipeline_result_dataclass():
    from src.core.pipeline import PipelineResult
    result = PipelineResult()
    assert result.success is True
    assert result.elapsed_seconds == 0.0
    assert result.errors == []
    assert result.topology_design == {}


def test_read_sample_requirements():
    req_path = Path(__file__).parent.parent / "demo" / "sample_requirements.txt"
    if req_path.exists():
        content = req_path.read_text(encoding="utf-8")
        assert len(content) > 100
        assert "Kafka" in content
        assert "flink" in content.lower() or "streaming" in content.lower()
