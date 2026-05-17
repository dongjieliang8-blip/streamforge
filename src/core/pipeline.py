"""Pipeline orchestrator — wires 5 agents together with structured data passing."""

import json
import time
from dataclasses import dataclass, field
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from src.core.llm_client import LLMClient, LLMConfig
from src.agents import designer, generator, optimizer, resilience, monitor

console = Console()


@dataclass
class PipelineResult:
    topology_design: dict = field(default_factory=dict)
    generated_code: dict = field(default_factory=dict)
    optimized_code: dict = field(default_factory=dict)
    resilience_config: dict = field(default_factory=dict)
    monitoring_config: dict = field(default_factory=dict)
    token_usage: dict = field(default_factory=dict)
    elapsed_seconds: float = 0.0
    errors: list[str] = field(default_factory=list)

    @property
    def success(self) -> bool:
        return len(self.errors) == 0


class StreamForgePipeline:
    """StreamForge pipeline: Designer -> Generator -> Optimizer -> Resilience -> Monitor."""

    def __init__(self, config: LLMConfig | None = None):
        self.client = LLMClient(config)
        self.result = PipelineResult()

    def run(self, requirements: str, framework: str = "flink") -> PipelineResult:
        """Execute the full 5-agent pipeline from requirements to production-ready code."""
        t0 = time.time()

        # Stage 1: Designer Agent
        console.print(Panel.fit(
            "[bold blue]STAGE 1/5: Designer Agent[/] -- designing stream topology",
            border_style="blue"
        ))
        self.result.topology_design = designer.run(requirements, self.client)
        self._print_designer_summary()

        # Stage 2: Generator Agent
        console.print(Panel.fit(
            "[bold yellow]STAGE 2/5: Generator Agent[/] -- generating processing code",
            border_style="yellow"
        ))
        self.result.generated_code = generator.run(
            self.result.topology_design, self.client
        )
        self._print_generator_summary()

        # Stage 3: Optimizer Agent
        console.print(Panel.fit(
            "[bold green]STAGE 3/5: Optimizer Agent[/] -- optimizing for throughput and latency",
            border_style="green"
        ))
        self.result.optimized_code = optimizer.run(
            self.result.generated_code, self.result.topology_design, self.client
        )
        self._print_optimizer_summary()

        # Stage 4: Resilience Agent
        console.print(Panel.fit(
            "[bold magenta]STAGE 4/5: Resilience Agent[/] -- adding fault tolerance",
            border_style="magenta"
        ))
        self.result.resilience_config = resilience.run(
            self.result.optimized_code, self.result.topology_design, self.client
        )
        self._print_resilience_summary()

        # Stage 5: Monitor Agent
        console.print(Panel.fit(
            "[bold red]STAGE 5/5: Monitor Agent[/] -- creating monitoring and alerting",
            border_style="red"
        ))
        self.result.monitoring_config = monitor.run(
            self.result.resilience_config, self.result.topology_design, self.client
        )
        self._print_monitor_summary()

        self.result.elapsed_seconds = time.time() - t0
        self._print_final_summary()
        return self.result

    def _print_designer_summary(self):
        r = self.result.topology_design
        if "error" in r:
            console.print(f"[yellow]Designer JSON parse error:[/] {r.get('error')}")
            return
        table = Table(title="Topology Design")
        table.add_column("Component", style="cyan")
        table.add_column("Count", style="magenta")
        table.add_row("Sources", str(len(r.get("sources", []))))
        table.add_row("Operators", str(len(r.get("operators", []))))
        table.add_row("Sinks", str(len(r.get("sinks", []))))
        table.add_row("Schemas", str(len(r.get("schemas", []))))
        console.print(table)
        console.print(f"[dim]{r.get('data_flow_description', '')[:120]}...[/dim]")

    def _print_generator_summary(self):
        r = self.result.generated_code
        if "error" in r:
            console.print(f"[yellow]Generator JSON parse error:[/] {r.get('error')}")
            return
        files = r.get("source_files", [])
        console.print(f"[yellow]Framework:[/] {r.get('framework', 'N/A')}")
        console.print(f"[yellow]Language:[/] {r.get('language', 'N/A')}")
        console.print(f"[yellow]Files generated:[/] {len(files)}")
        for f in files:
            console.print(f"  [bold]{f.get('file_path', 'unknown')}[/]")

    def _print_optimizer_summary(self):
        r = self.result.optimized_code
        if "error" in r:
            console.print(f"[yellow]Optimizer JSON parse error:[/] {r.get('error')}")
            return
        tp = r.get("throughput_optimizations", [])
        lat = r.get("latency_optimizations", [])
        console.print(f"[green]Throughput optimizations:[/] {len(tp)}")
        console.print(f"[green]Latency optimizations:[/] {len(lat)}")
        perf = r.get("performance_baseline", {})
        if perf:
            console.print(f"[dim]Estimated throughput: {perf.get('estimated_throughput', 'N/A')}[/]")
            console.print(f"[dim]Estimated p99 latency: {perf.get('estimated_latency_p99', 'N/A')}[/]")

    def _print_resilience_summary(self):
        r = self.result.resilience_config
        if "error" in r:
            console.print(f"[yellow]Resilience JSON parse error:[/] {r.get('error')}")
            return
        dlq = r.get("dead_letter_queues", [])
        cb = r.get("circuit_breakers", [])
        dq = r.get("data_quality_guards", [])
        console.print(f"[magenta]Dead Letter Queues:[/] {len(dlq)}")
        console.print(f"[magenta]Circuit Breakers:[/] {len(cb)}")
        console.print(f"[magenta]Data Quality Guards:[/] {len(dq)}")
        ck = r.get("checkpoint_config", {})
        if ck:
            console.print(f"[dim]Checkpoint mode: {ck.get('mode', 'N/A')}[/]")

    def _print_monitor_summary(self):
        r = self.result.monitoring_config
        if "error" in r:
            console.print(f"[yellow]Monitor JSON parse error:[/] {r.get('error')}")
            return
        metrics = r.get("metrics_config", {}).get("prometheus_rules", [])
        alerts = r.get("alerting_rules", [])
        slas = r.get("sla_definitions", [])
        console.print(f"[red]Metrics defined:[/] {len(metrics)}")
        console.print(f"[red]Alerting rules:[/] {len(alerts)}")
        console.print(f"[red]SLA definitions:[/] {len(slas)}")

    def _print_final_summary(self):
        console.print()
        console.print(Panel.fit(
            f"[bold]StreamForge Pipeline Complete[/]\n"
            f"Time: {self.result.elapsed_seconds:.1f}s\n"
            f"Errors: {len(self.result.errors)}",
            border_style="green" if self.result.success else "red"
        ))

    def save_report(self, path: str):
        """Save the full pipeline result as JSON."""
        with open(path, "w", encoding="utf-8") as f:
            json.dump({
                "topology_design": self.result.topology_design,
                "generated_code": self.result.generated_code,
                "optimized_code": self.result.optimized_code,
                "resilience_config": self.result.resilience_config,
                "monitoring_config": self.result.monitoring_config,
                "elapsed_seconds": self.result.elapsed_seconds,
                "errors": self.result.errors,
            }, f, ensure_ascii=False, indent=2)
        console.print(f"[green]Report saved to {path}[/]")

    def save_code(self, output_dir: str):
        """Save all generated code files to the output directory."""
        import os
        from pathlib import Path

        # Collect code files from all stages
        stages = [
            self.result.generated_code,
            self.result.optimized_code,
            self.result.resilience_config,
        ]
        seen_paths = set()

        for stage in stages:
            for key in ["source_files", "optimized_code_files", "modified_code_files"]:
                for file_info in stage.get(key, []):
                    fp = file_info.get("file_path", "")
                    content = file_info.get("content", "")
                    if fp and content and fp not in seen_paths:
                        full_path = Path(output_dir) / fp
                        full_path.parent.mkdir(parents=True, exist_ok=True)
                        full_path.write_text(content, encoding="utf-8")
                        seen_paths.add(fp)
                        console.print(f"  [green]Wrote:[/] {fp}")

        if seen_paths:
            console.print(f"[green]Saved {len(seen_paths)} code files to {output_dir}[/]")
        else:
            console.print("[yellow]No code files to save[/]")
