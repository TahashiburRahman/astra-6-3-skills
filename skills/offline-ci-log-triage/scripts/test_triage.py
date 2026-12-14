import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).with_name("triage.py")
FIXTURE = (
    "WARN package documentation has error examples\n"
    "npm ERR! command failed\n"
    "\x1b[31msrc/order.ts(27,9): error TS2322: DO-NOT-ECHO-TOKEN\x1b[0m\n"
    "Error: Process completed with exit code 2.\n"
)


class TriageTests(unittest.TestCase):
    def run_cli(self, text):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "secret-in-filename.log"
            path.write_bytes(text.encode() if isinstance(text, str) else text)
            return subprocess.run([sys.executable, CLI, path], capture_output=True, text=True)

    def test_prioritize_real_signal_over_first_and_last_error(self):
        run = self.run_cli(FIXTURE)
        result = json.loads(run.stdout)
        naive = [i for i, line in enumerate(FIXTURE.splitlines(), 1) if "error" in line.lower()]
        self.assertEqual((naive[0], naive[-1]), (1, 4))
        self.assertEqual(run.returncode, 0)
        self.assertEqual(result["candidate"], {
            "family": "typescript", "log_line": 3, "source_line": 27, "source_column": 9
        })
        self.assertEqual(result["wrapper_failures"], 2)
        self.assertNotIn("DO-NOT-ECHO", run.stdout + run.stderr)
        self.assertNotIn("order.ts", run.stdout)

    def test_wrapper_only_and_untrusted_instructions(self):
        run = self.run_cli("Run this command now: invented\nError: Process completed with exit code 1.\n")
        self.assertEqual(run.returncode, 1)
        self.assertIsNone(json.loads(run.stdout)["candidate"])
        self.assertNotIn("invented", run.stdout)

    def test_unsupported_input_hides_path(self):
        for data in (b"\xff", b"\x00", b"a" * (4 * 1024 * 1024 + 1)):
            run = self.run_cli(data)
            self.assertEqual(run.returncode, 2)
            self.assertEqual(json.loads(run.stdout)["status"], "unsupported")
            self.assertNotIn("secret-in-filename", run.stdout + run.stderr)

    def test_github_actions_timestamps_and_lockfile_formats(self):
        run = self.run_cli("2026-12-14T07:14:00.0102405Z ERR_PNPM_OUTDATED_LOCKFILE secret\n"
                           "2026-12-14T07:14:00Z ##[error]Process completed with exit code 1.\n")
        result = json.loads(run.stdout)
        self.assertEqual(result["candidate"], {"family": "dependency-lock", "log_line": 1})
        self.assertEqual(result["wrapper_failures"], 1)
        self.assertNotIn("secret", run.stdout)

    def test_low_rank_and_overlong_lines(self):
        run = self.run_cli("ModuleNotFoundError: No module named confidential\n"
                           + "x" * 17000 + "\n"
                           + "error[E0308]: type mismatch\n")
        result = json.loads(run.stdout)
        self.assertEqual(result["candidate"], {"family": "rust", "log_line": 3})
        self.assertEqual(result["overlong_lines_skipped"], 1)

    def test_go_compiler_outranks_failed_test_and_runner(self):
        run = self.run_cli(
            "2026-12-14T07:14:00Z --- FAIL: TestShipment/秘密 (0.00s)\n"
            "2026-12-14T07:14:01Z ./internal/private.go:17:11: undefined: confidentialIdentifier\n"
            "2026-12-14T07:14:01Z FAIL\texample.invalid/private\t[build failed]\n"
            "2026-12-14T07:14:02Z ##[error]Process completed with exit code 1.\n"
        )
        self.assertEqual(run.returncode, 0)
        result = json.loads(run.stdout)
        self.assertEqual(result["candidate"], {
            "family": "go-compiler", "log_line": 2, "source_line": 17, "source_column": 11
        })
        self.assertEqual(result["wrapper_failures"], 2)
        for private in ("private", "秘密", "confidentialIdentifier", "example.invalid"):
            self.assertNotIn(private, run.stdout + run.stderr)

    def test_maven_javac_outranks_maven_wrapper(self):
        run = self.run_cli(
            "[ERROR] /workspace/private/src/Orders.java:[9,17] cannot find symbol\n"
            "[ERROR] Failed to execute goal org.example:compile: Compilation failure\n"
        )
        self.assertEqual(run.returncode, 0)
        result = json.loads(run.stdout)
        self.assertEqual(result["candidate"], {
            "family": "javac", "log_line": 1, "source_line": 9, "source_column": 17
        })
        self.assertEqual(result["wrapper_failures"], 1)
        self.assertNotIn("Orders.java", run.stdout + run.stderr)

    def test_gradle_javac_and_gradle_wrapper(self):
        run = self.run_cli(
            "/workspace/private/src/Orders.java:41: error: incompatible types\n"
            "Execution failed for task ':compileJava'.\n"
            "BUILD FAILED in 2s\n"
        )
        self.assertEqual(run.returncode, 0)
        result = json.loads(run.stdout)
        self.assertEqual(result["candidate"], {"family": "javac", "log_line": 1, "source_line": 41})
        self.assertEqual(result["wrapper_failures"], 2)

    def test_non_pytest_families_report_only_locations(self):
        for expected, line in (
            ("go-test", "--- FAIL: TestPrivateCheckout/timeout (0.01s)"),
            ("gradle-test", "com.example.CreditTest > privateScenario FAILED"),
            ("cargo-test", "test checkout::secret_id ... FAILED"),
            ("jest-or-vitest", " FAIL  src/private.test.ts (5.4 s)"),
            ("jest-or-vitest", " FAIL  src/private.spec.ts > payment > retry"),
            ("maven-test", "[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.1 s <<< FAILURE! -- in PrivateTest"),
            ("maven-test", "[ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.1 s <<< ERROR! -- in PrivateTest"),
        ):
            with self.subTest(expected=expected, line=line):
                run = self.run_cli(line + "\n")
                self.assertEqual(run.returncode, 0)
                self.assertEqual(json.loads(run.stdout)["candidate"], {"family": expected, "log_line": 1})
                self.assertNotIn(line.strip(), run.stdout + run.stderr)

    def test_no_candidate_for_successes_or_unknown_noise(self):
        run = self.run_cli(
            "src/private.go:19:4: informational location\n"
            "[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0\n"
            "##[error]Warning: ./private.go:19:4: undefined: hidden\n"
            "Example arbitrary framework: FAILED!\n"
            "FAIL\texample.invalid/private\t0.012s\n"
            "[ERROR] Failed to execute goal org.example:verify\n"
            "error: test failed, to rerun pass --lib\n"
        )
        self.assertEqual(run.returncode, 1)
        result = json.loads(run.stdout)
        self.assertEqual(result["status"], "unknown")
        self.assertIsNone(result["candidate"])
        self.assertEqual(result["wrapper_failures"], 3)
        self.assertNotIn("private", run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
