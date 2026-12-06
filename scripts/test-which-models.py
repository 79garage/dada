"""Tests for skills/dada-setup/scripts/which_models.py. No account or model calls."""

import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

MODULE = Path(__file__).resolve().parents[1] / "skills/dada-setup/scripts/which_models.py"
spec = importlib.util.spec_from_file_location("which_models", MODULE)
wm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wm)


class WhichModelsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name) / "home"
        self.project = Path(self.temp.name) / "project"
        self.home.mkdir()
        self.project.mkdir()
        env = {k: v for k, v in os.environ.items()
               if k not in ("ANTHROPIC_MODEL", "CLAUDECODE", "CLAUDE_PROJECT_DIR", "CODEX_HOME", "CODEX_SANDBOX")}
        env["HOME"] = str(self.home)
        p = patch.dict(os.environ, env, clear=True)
        p.start()
        self.addCleanup(p.stop)

    def run_tool(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            wm.main(["--project", str(self.project)] + list(args))
        return out.getvalue()

    def write(self, rel, text, base=None):
        path = (base or self.home) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_claude_defaults_without_config(self):
        out = self.run_tool("--host", "claude")
        self.assertIn("large  -> opus  [claude preset]", out)
        self.assertIn("dada config: none", out)

    def test_existing_plain_config_still_works_on_claude(self):
        self.write(".dada/config.md", "small: haiku\nlarge: claude-opus-5-5   # note\n")
        out = self.run_tool("--host", "claude")
        self.assertIn("large  -> claude-opus-5-5  [config large]", out)
        self.assertIn("small  -> haiku  [config small]", out)

    def test_claude_names_not_used_on_other_host(self):
        self.write(".dada/config.md", "small: haiku\nlarge: opus\nopenbot.large: smart\n")
        out = self.run_tool("--host", "openbot")
        self.assertIn("large  -> smart  [config openbot.large]", out)
        self.assertIn("small  -> session model  [not set; config small: haiku is another vendor's name, set openbot.small]", out)
        self.assertIn("medium -> session model  [not set]", out)

    def test_codex_preset_and_claude_config_not_leaked(self):
        self.write(".dada/config.md", "small: haiku\nlarge: opus\nmedium: my-gpt\n")
        out = self.run_tool("--host", "codex")
        self.assertIn("small  -> gpt-6-luna  [codex preset; config small: haiku", out)
        self.assertIn("large  -> gpt-6.2-astra  [codex preset;", out)
        self.assertIn("medium -> my-gpt  [config medium]", out)
        self.assertIn("max    -> session model  [not set]", out)
        self.assertNotIn("-> opus", out)

    def test_gpt_name_not_sent_to_claude(self):
        self.write(".dada/config.md", "large: gpt-6.2-astra\n")
        out = self.run_tool("--host", "claude")
        self.assertIn("large  -> opus  [claude preset; config large: gpt-6.2-astra", out)

    def test_chatgpt_uses_picker(self):
        out = self.run_tool("--host", "chatgpt")
        self.assertIn("dada cannot switch it", out)
        self.assertIn("large  -> session model", out)

    def test_presets_table_parses(self):
        presets = wm.load_presets()
        self.assertEqual(presets["claude"], {"small": "haiku", "medium": "sonnet", "large": "opus", "max": "fable"})
        self.assertEqual(set(presets["codex"]), {"small", "medium", "large"})
        self.assertEqual(presets["openbot"], {})

    def test_project_config_wins(self):
        self.write(".dada/config.md", "large: opus\n")
        self.write(".dada/config.md", "large: claude-fable-5-2\n", base=self.project)
        out = self.run_tool("--host", "claude")
        self.assertIn("large  -> claude-fable-5-2", out)

    def test_claude_session_model_from_settings_and_env(self):
        self.write(".claude/settings.json", json.dumps({"model": "sonnet", "env": {"X": "secret"}}))
        self.assertIn("session model: sonnet", self.run_tool("--host", "claude"))
        os.environ["ANTHROPIC_MODEL"] = "claude-opus-5-5"
        self.assertIn("session model: claude-opus-5-5 (from ANTHROPIC_MODEL)", self.run_tool("--host", "claude"))

    def test_codex_top_level_model_only(self):
        self.write(".codex/config.toml", 'model = "gpt-x"\n[profiles.fast]\nmodel = "gpt-mini"\n')
        out = self.run_tool("--host", "codex")
        self.assertIn("session model: gpt-x", out)
        self.assertNotIn("gpt-mini", out)

    def test_openbot_preset_and_no_secrets(self):
        cfg = {"providers": {"openrouter": {"apiKey": "sk-or-SECRET123"}},
               "modelPresets": {"smart": {"provider": "openrouter", "model": "anthropic/claude-opus-4.5"},
                                "fast": {"provider": "openrouter", "model": "openai/gpt-mini"}},
               "agents": {"defaults": {"modelPreset": "smart"}}}
        self.write(".openbot/config.json", json.dumps(cfg))
        out = self.run_tool("--host", "openbot")
        self.assertIn("session model: anthropic/claude-opus-4.5 (preset smart)", out)
        self.assertIn("fast = openai/gpt-mini", out)
        self.assertNotIn("SECRET", out)
        self.assertNotIn("sk-", out)

    def test_unknown_host_and_broken_files(self):
        self.write(".openbot/config.json", "{not json")
        out = self.run_tool("--host", "cursor")
        self.assertIn("session model: not found", out)
        self.assertIn("large  -> session model  [not set]", out)
        self.run_tool("--host", "openbot")  # broken JSON must not raise

    def test_odd_values_are_dropped(self):
        self.write(".dada/config.md", "large: $(rm -rf ~)\nsmall: ok-model\n")
        out = self.run_tool("--host", "other")
        self.assertIn("small  -> ok-model", out)
        self.assertNotIn("rm -rf", out)


if __name__ == "__main__":
    unittest.main()
