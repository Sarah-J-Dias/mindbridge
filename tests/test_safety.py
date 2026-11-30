import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import anthropic  # noqa: E402

from agents import safety  # noqa: E402


def _reply(text):
    return SimpleNamespace(content=[SimpleNamespace(type="text", text=text)])


class LlmCheckTests(unittest.TestCase):
    def _run(self, reply=None, error=None, key="test-key"):
        with (
            patch.dict(os.environ, {"ANTHROPIC_API_KEY": key}),
            patch("anthropic.Anthropic") as client,
        ):
            create = client.return_value.messages.create
            if error is not None:
                create.side_effect = error
            else:
                create.return_value = _reply(reply)
            return safety.llm_check("I finally figured out my exit plan"), create

    def test_crisis_verdict_escalates(self):
        result, create = self._run("CRISIS")
        self.assertTrue(result)
        request = create.call_args.kwargs
        self.assertIn("exit plan", request["messages"][0]["content"])
        self.assertIn("CRISIS or SAFE", request["system"])

    def test_safe_verdict_does_not_escalate(self):
        result, _ = self._run("SAFE")
        self.assertFalse(result)

    def test_unexpected_reply_escalates(self):
        result, _ = self._run("I'm not sure")
        self.assertTrue(result)

    def test_api_failure_escalates(self):
        error = anthropic.APIConnectionError(request=SimpleNamespace())
        result, _ = self._run(error=error)
        self.assertTrue(result)

    def test_no_api_key_leaves_decision_to_keywords(self):
        for key in ("", "your-key-here"):
            result, create = self._run("CRISIS", key=key)
            self.assertFalse(result)
            create.assert_not_called()

    def test_keyword_match_skips_llm(self):
        with patch.object(safety, "llm_check") as llm:
            self.assertTrue(safety.is_crisis("I want to die"))
            llm.assert_not_called()


if __name__ == "__main__":
    unittest.main()
