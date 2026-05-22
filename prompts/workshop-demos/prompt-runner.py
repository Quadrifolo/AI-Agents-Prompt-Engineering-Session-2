#!/usr/bin/env python3
"""
prompt-runner.py — Execute a prompt from a markdown file against an LLM.

Usage:
    python3 prompt-runner.py prompts/workshop-demos/demo4-react-loop.md

Env:
    LLM_PROVIDER   openai | anthropic
    LLM_MODEL      gpt-4o | claude-3-5-sonnet-20241022
    LLM_API_KEY    your API key
"""

import os
import sys
import json
import subprocess
import re
from pathlib import Path


def extract_prompt(md_path: str) -> str:
    text = Path(md_path).read_text()
    # Pull content between ```...``` fences; fallback to full file
    fences = re.findall(r'```(?:\w+)?\n(.*?)```', text, re.DOTALL)
    return fences[0].strip() if fences else text.strip()


def run_openai(prompt: str) -> str:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("LLM_API_KEY"))
    resp = client.chat.completions.create(
        model=os.getenv("LLM_MODEL", "gpt-4o"),
        messages=[{"role": "user", "content": prompt}],
        max_tokens=2048,
    )
    return resp.choices[0].message.content


def run_anthropic(prompt: str) -> str:
    import anthropic
    client = anthropic.Anthropic(api_key=os.getenv("LLM_API_KEY"))
    resp = client.messages.create(
        model=os.getenv("LLM_MODEL", "claude-3-5-sonnet-20241022"),
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.content[0].text


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 prompt-runner.py <markdown-file>")
        sys.exit(1)

    md_path = sys.argv[1]
    prompt = extract_prompt(md_path)
    provider = os.getenv("LLM_PROVIDER", "openai")

    runners = {"openai": run_openai, "anthropic": run_anthropic}
    runner = runners.get(provider)
    if not runner:
        print(f"Unknown provider: {provider}. Use openai or anthropic.")
        sys.exit(1)

    result = runner(prompt)
    print("=== LLM OUTPUT ===")
    print(result)

    # Save to output/
    out_dir = Path("output")
    out_dir.mkdir(exist_ok=True)
    out_file = out_dir / f"{Path(md_path).stem}-result.txt"
    out_file.write_text(result)
    print(f"\nSaved to: {out_file}")


if __name__ == "__main__":
    main()
