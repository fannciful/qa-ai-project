import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / '.gemini/hooks/guard.py'


def invoke(mode, payload):
    result = subprocess.run([sys.executable, str(HOOK), mode], input=json.dumps(payload), text=True, capture_output=True, check=True)
    return json.loads(result.stdout)


if __name__ == '__main__':
    result = invoke('security', {'tool_input': {'content': 'api_key = "' + 'sk-' + 'fakeexample1234567890"'}})
    assert result['decision'] == 'deny', result
    print('Security:', result['reason'])
    path = ROOT / 'tests/ui/_guard_demo.py'
    if path.exists():
        raise FileExistsError(path)
    try:
        path.write_text('import time\ntime.sleep(1)\n')
        result = invoke('quality', {'tool_input': {'file_path': str(path)}})
        assert result['decision'] == 'deny', result
        print('Quality:', result['reason'])
    finally:
        path.unlink(missing_ok=True)
    if '--verify' in sys.argv:
        result = invoke('verify', {})
        print('Verification:', result['reason'])
        assert result['decision'] == 'allow', result
