"""
StreamForge - Multi-Agent Real-Time Stream Processing Pipeline Builder
Entry point for the 5-agent stream processing pipeline.
"""

import argparse
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from src.core.pipeline import StreamForgePipeline


def main():
    """Main entry point for StreamForge."""
    parser = argparse.ArgumentParser(
        description="StreamForge: Multi-Agent Real-Time Stream Processing Pipeline Builder"
    )
    parser.add_argument(
        "--requirements", "-r",
        type=str,
        required=True,
        help="Path to stream processing requirements file (text) or inline requirements string"
    )
    parser.add_argument(
        "--framework", "-f",
        type=str,
        default="flink",
        choices=["flink", "spark_streaming", "kafka_streams"],
        help="Target stream processing framework (default: flink)"
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        default="output/streamforge_report.json",
        help="Output path for the full pipeline report (default: output/streamforge_report.json)"
    )
    parser.add_argument(
        "--code-output",
        type=str,
        default="output/generated_code",
        help="Output directory for generated code files (default: output/generated_code)"
    )
    parser.add_argument(
        "--save-code",
        action="store_true",
        help="Save generated code files to code-output directory"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose output"
    )

    args = parser.parse_args()

    # Load environment variables
    load_dotenv()

    # Validate API key
    api_key = os.getenv("MIMO_API_KEY")
    if not api_key:
        print("Error: MIMO_API_KEY not found. Copy .env.example to .env and set your API key.")
        sys.exit(1)

    # Initialize pipeline
    pipeline = StreamForgePipeline()

    # Read requirements
    req_path = Path(args.requirements)
    if req_path.exists():
        requirements = req_path.read_text(encoding="utf-8")
    else:
        # Treat as inline requirements string
        requirements = args.requirements

    print("=" * 60)
    print("StreamForge: Multi-Agent Stream Processing Pipeline Builder")
    print("=" * 60)
    print(f"Framework: {args.framework}")
    print(f"Requirements: {args.requirements}")
    print()

    # Run the full 5-agent pipeline
    print("[1/5] Designer Agent: Designing stream processing topology...")
    result = pipeline.run(requirements, framework=args.framework)

    # Save report
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    pipeline.save_report(str(output_path))

    # Save code if requested
    if args.save_code:
        print()
        print("Saving generated code files...")
        pipeline.save_code(args.code_output)

    print()
    if result.success:
        print("Pipeline complete! All 5 agents finished successfully.")
    else:
        print(f"Pipeline completed with {len(result.errors)} errors:")
        for err in result.errors:
            print(f"  - {err}")


if __name__ == "__main__":
    main()
