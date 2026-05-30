"""
Usage examples for the update_agents_model.py script:

1. Change only the model across ALL clusters:
   (This will also remove the 'options' and 'reasoningEffort' block if it existed)
   python update_agents_model.py --model "github-copilot/gpt-4o"

2. Change both the model AND the reasoning parameter across ALL clusters:
   python update_agents_model.py --model "openai/gpt-5.2" --reasoning "high"

3. Change only the model in a SPECIFIC cluster (e.g., core-development):
   python update_agents_model.py --model "github-copilot/claude-sonnet-4.6" --cluster "core-development"

4. Change both the model AND the reasoning parameter in a SPECIFIC cluster (e.g., data-ai):
   python update_agents_model.py --model "openai/gpt-5.3-codex" --reasoning "medium" --cluster "data-ai"
"""


import os
import glob
import argparse


def update_agent_file(filepath, new_model, new_reasoning):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        if not lines or lines[0].strip() != '---':
            print(f"[SKIP] No frontmatter: {os.path.basename(filepath)}")
            return

        end_index = -1
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                end_index = i
                break

        if end_index == -1:
            print(f"[SKIP] Invalid frontmatter: {os.path.basename(filepath)}")
            return

        header_lines = lines[1:end_index]
        cleaned_header = []

        i = 0
        while i < len(header_lines):
            line = header_lines[i]
            if line.startswith('model:'):
                i += 1
            elif line.startswith('options:'):
                i += 1
                while i < len(header_lines) and header_lines[i].startswith((' ', '\t')):
                    i += 1
            else:
                cleaned_header.append(line)
                i += 1

        insert_lines = [f'model: {new_model}\n']
        if new_reasoning:
            insert_lines.append('options:\n')
            insert_lines.append(f'  reasoningEffort: {new_reasoning}\n')

        final_content = [lines[0]] + insert_lines + cleaned_header + lines[end_index:]

        with open(filepath, 'w', encoding='utf-8') as f:
            f.writelines(final_content)

        print(f"[UPDATED] {os.path.basename(filepath)}")

    except Exception as e:
        print(f"[ERROR] {os.path.basename(filepath)}: {str(e)}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', type=str, required=True)
    parser.add_argument('--reasoning', type=str)
    parser.add_argument('--cluster', type=str)

    args = parser.parse_args()

    base_path = os.path.expanduser('~/.config/opencode/agents')
    if args.cluster:
        search_pattern = os.path.join(base_path, args.cluster, '**', '*.md')
    else:
        search_pattern = os.path.join(base_path, '**', '*.md')

    files = glob.glob(search_pattern, recursive=True)

    if not files:
        print("No agent files found.")
        return

    print(f"Found {len(files)} files. Setting model to: {args.model}")
    if args.reasoning:
        print(f"Setting reasoningEffort to: {args.reasoning}")
    if args.cluster:
        print(f"Target cluster: {args.cluster}")
    print("")

    for filepath in files:
        update_agent_file(filepath, args.model, args.reasoning)

    print("\nProcess complete.")


if __name__ == "__main__":
    main()
