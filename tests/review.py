"""Run from the checkout after cargo build --release."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as directory:
    out = Path(directory)
    plan = out / 'plan.json'
    ledger = out / 'ledger.json'
    actor = dict(actor=True, rect=[611,187,172,297], frames=[12], focus='Salute')
    def run(code):
        plan.write_text(json.dumps({'master':actor}))
        result = subprocess.run([sys.executable,'.agents/skills/celforge-cinematics/references/review_assets.py',
                                 'examples/last-train.cine',plan,out,'--cli','target/release/celforge','--check'],
                                text=True,capture_output=True)
        assert result.returncode == code, result
        return result
    assert 'actor needs' in run(1).stderr
    actor['frames'] = [12,186,258]
    assert len(json.loads(run(1).stdout)['pending']) == 3
    def accept_fixture():
        rows = json.loads(ledger.read_text())
        for row in rows.values():
            row.update(verified=True,observation='test',decision='test')
        ledger.write_text(json.dumps(rows))
        run(0)
    accept_fixture()
    actor['focus'] = 'Sleeve'
    assert len(json.loads(run(1).stdout)['pending']) == 3
    accept_fixture()
    actor['rect'][0] += 1
    assert len(json.loads(run(1).stdout)['pending']) == 3
print('Review coverage, acceptance and invalidation passed')
