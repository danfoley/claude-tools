import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parents[1] / "understand-first" / "hooks" / "session-start"


class SessionStartWhileOffTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.plugin = Path(folder.name) / "plugin"
        self.data = Path(folder.name) / "data"
        self.data.mkdir()
        shutil.copytree(HOOK.parent, self.plugin / "hooks")
        (self.plugin / ".claude-plugin").mkdir()
        (self.plugin / ".claude-plugin" / "plugin.json").write_text('{"version": "9.9.9"}')
        (self.data / "ledger.md").write_text("stage: 1\n")

    def start_session(self):
        environment = {**os.environ, "UNDERSTAND_FIRST_DATA": str(self.data), "NO_COLOR": "1"}
        payload = json.dumps({"hook_event_name": "SessionStart", "source": "startup"})
        result = subprocess.run(
            [str(self.plugin / "hooks" / "session-start")],
            env=environment,
            input=payload,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_the_rules_are_loaded_while_on(self):
        context = json.loads(self.start_session())["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Understand-first", context)

    def test_nothing_is_printed_while_off(self):
        (self.data / "off").touch()
        self.assertEqual(self.start_session(), "")

    def test_no_update_notice_is_recorded_while_off(self):
        (self.data / "off").touch()
        self.start_session()
        self.assertFalse((self.data / "last-seen-version").exists())


if __name__ == "__main__":
    unittest.main()
