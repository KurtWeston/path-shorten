"""Tests for CLI interface."""

import pytest
from click.testing import CliRunner
from path_shorten.cli import main


class TestCLI:
    """Test CLI commands."""

    def test_no_paths_error(self):
        runner = CliRunner()
        result = runner.invoke(main, [])
        assert result.exit_code == 1
        assert "No paths provided" in result.output

    def test_single_path(self):
        runner = CliRunner()
        result = runner.invoke(main, ["/home/user/projects/myapp/src"])
        assert result.exit_code == 0
        assert len(result.output.strip()) > 0

    def test_multiple_paths(self):
        runner = CliRunner()
        result = runner.invoke(main, [
            "/home/user/projects/app1",
            "/home/user/projects/app2"
        ])
        assert result.exit_code == 0
        lines = result.output.strip().split("\n")
        assert len(lines) == 2

    def test_max_length_option(self):
        runner = CliRunner()
        result = runner.invoke(main, [
            "--max-length", "20",
            "/home/user/very/long/path/to/file"
        ])
        assert result.exit_code == 0

    def test_strategy_option(self):
        runner = CliRunner()
        result = runner.invoke(main, [
            "--strategy", "vowel",
            "/home/user/projects"
        ])
        assert result.exit_code == 0

    def test_keep_leading_trailing(self):
        runner = CliRunner()
        result = runner.invoke(main, [
            "--keep-leading", "2",
            "--keep-trailing", "2",
            "/home/user/projects/myapp/src"
        ])
        assert result.exit_code == 0

    def test_no_tilde_flag(self):
        runner = CliRunner()
        result = runner.invoke(main, [
            "--no-tilde",
            "~/projects/myapp"
        ])
        assert result.exit_code == 0

    def test_no_color_flag(self):
        runner = CliRunner()
        result = runner.invoke(main, [
            "--no-color",
            "/home/user/projects"
        ])
        assert result.exit_code == 0

    def test_stdin_input(self):
        runner = CliRunner()
        result = runner.invoke(main, ["--stdin"], input="/home/user/projects\n/home/user/docs\n")
        assert result.exit_code == 0
        lines = result.output.strip().split("\n")
        assert len(lines) == 2

    def test_version_option(self):
        runner = CliRunner()
        result = runner.invoke(main, ["--version"])
        assert result.exit_code == 0
