import ast
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def output(ok, msg):
    print(json.dumps({'decision': 'allow' if ok else 'deny', 'reason': msg, 'systemMessage': msg}))


def quality(path):
    if not path.is_file() or path.suffix != '.py':
        return True, 'No Python edit'
    tree = ast.parse(path.read_text())
    if {'ui', 'pages'} & set(path.parts):
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and (getattr(node.func, 'attr', '') == 'sleep' or getattr(node.func, 'id', '') == 'sleep'):
                return False, 'Forbidden sleep in UI code'
    return run(['-m', 'ruff', 'check', str(path)])


def run(args):
    result = subprocess.run([sys.executable, *args], check=False, cwd=ROOT, capture_output=True, text=True, timeout=120)
    return result.returncode == 0, (result.stdout + result.stderr)[-3500:]


def main():
    mode = sys.argv[1]
    event = json.load(sys.stdin)
    data = event.get('tool_input', {})
    path = ROOT / data.get('file_path', '')
    if mode == 'security':
        content = '\n'.join(str(v) for v in data.values())
        secret = re.search(r"(?i)(?:api_key|password|token|secret)\s*[:=]\s*['\"][^'\"\s]{8,}|sk-[A-Za-z0-9_-]{16,}|AKIA[A-Z0-9]{16}", content)
        output(not bool(secret), 'Potential secret blocked' if secret else 'Security check passed')
    elif mode == 'quality':
        output(*quality(path))
    elif mode == 'verify':
        ok, msg = run(['-m', 'ruff', 'check', '.'])
        if ok:
            ok, msg = run(['-m', 'pytest', '-q', '--alluredir=allure-results', '--clean-alluredir'])
        output(ok, msg)
    else:
        output(False, 'Unknown hook mode')


if __name__ == '__main__':
    try:
        main()
    except (
        IndexError,
        json.JSONDecodeError,
        OSError,
        SyntaxError,
        ValueError,
        KeyError,
        AttributeError,
        TypeError,
        subprocess.SubprocessError,
    ) as exc:
        output(False, f'Guard error: {exc}')
