from pathlib import Path
import unittest


WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/build_and_release.yaml"


class WindowsWorkflowTests(unittest.TestCase):
    def test_windows_skia_archive_uses_7zip(self):
        workflow = WORKFLOW.read_text()
        start = workflow.index('if [[ "${{ runner.os }}" == "Windows" ]] ; then')
        end = workflow.index("elif [[", start)
        windows_branch = workflow[start:end]

        self.assertIn("7z x Skia-Windows-Release-x64.zip -oskia", windows_branch)
        self.assertNotIn("unzip ", windows_branch)


if __name__ == "__main__":
    unittest.main()
