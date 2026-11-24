import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import plugin_switch
import sync as sync_command


class TemporaryDataFolder(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.data = Path(folder.name) / "data"


class PluginSwitchTest(TemporaryDataFolder):
    def test_the_plugin_is_on_when_there_is_no_switch_file(self):
        self.assertFalse(plugin_switch.is_off(self.data))

    def test_turning_off_creates_the_data_folder_and_the_switch(self):
        plugin_switch.turn_off(self.data)
        self.assertTrue(plugin_switch.is_off(self.data))

    def test_turning_on_removes_the_switch(self):
        plugin_switch.turn_off(self.data)
        plugin_switch.turn_on(self.data)
        self.assertFalse(plugin_switch.is_off(self.data))

    def test_turning_on_when_already_on_is_fine(self):
        plugin_switch.turn_on(self.data)
        self.assertFalse(plugin_switch.is_off(self.data))

    def test_turning_off_twice_is_fine(self):
        plugin_switch.turn_off(self.data)
        plugin_switch.turn_off(self.data)
        self.assertTrue(plugin_switch.is_off(self.data))


class SyncHooksWhileOffTest(TemporaryDataFolder):
    def run_hook(self, action):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), mock.patch.object(sync_command, "with_sync") as with_sync:
            code = sync_command.main([action], self.data)
        return code, output.getvalue(), with_sync

    def test_tick_and_push_do_nothing_while_off(self):
        plugin_switch.turn_off(self.data)
        for action in ("tick", "push"):
            code, output, with_sync = self.run_hook(action)
            self.assertEqual((code, output), (0, ""), action)
            with_sync.assert_not_called()

    def test_tick_and_push_still_run_while_on(self):
        self.data.mkdir()
        for action in ("tick", "push"):
            _, _, with_sync = self.run_hook(action)
            with_sync.assert_called_once()

    def test_manual_commands_still_work_while_off(self):
        plugin_switch.turn_off(self.data)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = sync_command.main(["status"], self.data)
        self.assertEqual(code, 0)
        self.assertNotEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
