"""Compare a bare DictReader import with a guarded CSV shape preflight on the same export."""
import csv
import io
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
# Fictional CRM export: a normalized header collision, a quoted multiline
# note, a leading-zero identifier that must remain text, and a short record.
SOURCE = ('ID,Contact, contact ,Notes\r\n'
          '0007,team,billing,"call\r\nback"\r\n'
          '0012,support,ops\r\n')


def main():
    bare = list(csv.DictReader(io.StringIO(SOURCE, newline="")))
    with TemporaryDirectory() as temp:
        path = Path(temp) / "synthetic.csv"
        path.write_bytes(SOURCE.encode("utf-8"))
        run = subprocess.run([sys.executable, str(ROOT/"skills/data-shape-preflight/scripts/preflight.py"), str(path)],
                             text=True, capture_output=True, check=False, timeout=10)
        guarded = json.loads(run.stdout)
        assert path.read_bytes() == SOURCE.encode("utf-8")
    result = {"bare_import_accepted_records": len(bare), "guarded_exit": run.returncode,
              "duplicate_header_positions": guarded["duplicate_header_positions"],
              "wrong_width_logical_records": guarded["bad_width_first_10_records"],
              "leading_zero_count_on_well_shaped_id_rows": guarded["leading_zero_cells_by_column"][0],
              "raw_id_exposed_in_report": "0007" in run.stdout or "0012" in run.stdout}
    assert result == {"bare_import_accepted_records": 2, "guarded_exit": 1, "duplicate_header_positions": [[2, 3]],
                      "wrong_width_logical_records": [3], "leading_zero_count_on_well_shaped_id_rows": 1,
                      "raw_id_exposed_in_report": False}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
