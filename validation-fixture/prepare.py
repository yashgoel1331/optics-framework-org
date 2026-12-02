from pathlib import Path
import sys
import time
import urllib.error
import urllib.request

scenario = sys.argv[1]
if scenario == 'wait':
    deadline = time.monotonic() + 15
    while True:
        try:
            with urllib.request.urlopen('http://127.0.0.1:8766/index.html', timeout=1) as response:
                if response.status == 200:
                    break
        except (urllib.error.URLError, TimeoutError):
            if time.monotonic() >= deadline:
                raise
        time.sleep(0.1)
elif scenario == 'failing':
    modules = Path('birch-tests/modules.csv')
    modules.write_text(modules.read_text().replace('Ready for testing', 'This heading does not exist'))
elif scenario == 'startup-failure':
    Path('birch-tests/test_cases.csv').rename('birch-tests/test_cases.unrecognized')
elif scenario == 'missing-report':
    output = Path('birch-tests/execution_output')
    output.mkdir()
    (output / 'ci').write_text('occupied')
elif scenario != 'passing':
    raise SystemExit(f'Unknown scenario: {scenario}')
