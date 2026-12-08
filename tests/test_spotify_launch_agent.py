import plistlib
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


WATCHER_DIR = Path(__file__).parents[1] / "extras" / "spotify_mac_watcher"


@pytest.fixture
def launch_agent_environment(tmp_path):
    script_dir = tmp_path / "watcher"
    shutil.copytree(WATCHER_DIR, script_dir, ignore=shutil.ignore_patterns(".env", "*.json", "__pycache__"))
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    home = tmp_path / "home"
    home.mkdir()
    calls = tmp_path / "launchctl-calls"
    commands = {
        "python3": '#!/bin/bash\nexec "$REAL_PYTHON" "$@"\n',
        "plutil": '#!/bin/bash\nif [[ "$1" == -extract ]]; then printf "%s\\n" "$CONFIGURED_PYTHON"; fi\n',
        "launchctl": '#!/bin/bash\necho "$*" >> "$CALLS"\nif [[ "$1" == print ]]; then printf "%s\\n" "$AGENT_STATUS"; fi\n',
        "sfltool": '#!/bin/bash\nexit 0\n',
        "curl": '#!/bin/bash\nexit 0\n',
    }
    for name, contents in commands.items():
        command = bin_dir / name
        command.write_text(contents)
        command.chmod(0o755)
    env = dict(HOME=str(home), PATH=f"{bin_dir}:/usr/bin:/bin",
               REAL_PYTHON=sys.executable, CALLS=str(calls), AGENT_STATUS="state = running\npid = 123")
    (script_dir / ".env").write_text("PI_BASE_URL=http://pi.test\n")
    return script_dir, bin_dir, home, calls, env


def test_installer_uses_and_pins_python_from_path(launch_agent_environment):
    script_dir, bin_dir, home, calls, env = launch_agent_environment
    result = subprocess.run(["bash", str(script_dir / "install_launch_agent.sh")], env=env, capture_output=True, text=True)

    assert result.returncode == 0, result.stdout + result.stderr
    with (home / "Library/LaunchAgents/com.inkypi.spotify-mac-watcher.plist").open("rb") as plist_file:
        config = plistlib.load(plist_file)
    assert config["EnvironmentVariables"]["PYTHON_BIN"] == str(bin_dir / "python3")
    assert "bootstrap" in calls.read_text()


def test_installer_rejects_broken_python_before_replacing_agent(launch_agent_environment):
    script_dir, bin_dir, home, calls, env = launch_agent_environment
    broken_python = bin_dir / "broken-python"
    broken_python.write_text('#!/bin/bash\necho "Xcode license not accepted" >&2\nexit 69\n')
    broken_python.chmod(0o755)
    env["PYTHON_BIN"] = str(broken_python)
    plist = home / "Library/LaunchAgents/com.inkypi.spotify-mac-watcher.plist"
    plist.parent.mkdir(parents=True)
    plist.write_text("existing agent")

    result = subprocess.run(["bash", str(script_dir / "install_launch_agent.sh")], env=env, capture_output=True, text=True)

    assert result.returncode != 0
    assert "before changing the login service" in result.stderr
    assert plist.read_text() == "existing agent"
    assert not calls.exists()


def test_status_reports_broken_configured_python(launch_agent_environment):
    script_dir, bin_dir, home, calls, env = launch_agent_environment
    broken_python = bin_dir / "broken-python"
    broken_python.write_text('#!/bin/bash\nexit 69\n')
    broken_python.chmod(0o755)
    env["CONFIGURED_PYTHON"] = str(broken_python)

    result = subprocess.run(["bash", str(script_dir / "check_status.sh")], env=env, capture_output=True, text=True)

    assert result.returncode == 1
    assert f"Python: NOT WORKING ({broken_python})" in result.stdout
    assert "PYTHON_BIN=/path/to/python3" in result.stdout


@pytest.mark.parametrize("status, expected", [
    ("state = running\npid = 123", "Watcher: running"),
    ("state = spawn scheduled\nlast exit code = 69", "Watcher: LOADED BUT NOT RUNNING"),
])
def test_status_distinguishes_loaded_agent_from_running_process(launch_agent_environment, status, expected):
    script_dir, bin_dir, home, calls, env = launch_agent_environment
    env["AGENT_STATUS"] = status
    env["PYTHON_BIN"] = str(bin_dir / "python3")
    result = subprocess.run(["bash", str(script_dir / "check_status.sh")], env=env, capture_output=True, text=True)

    assert result.returncode == 0, result.stdout + result.stderr
    assert expected in result.stdout
    assert "Python: working" in result.stdout


def test_launch_agent_is_configured_for_login_and_persistent_logs():
    plist_path = (
        Path(__file__).parents[1]
        / "extras"
        / "spotify_mac_watcher"
        / "com.inkypi.spotify-mac-watcher.plist"
    )
    with plist_path.open("rb") as plist_file:
        config = plistlib.load(plist_file)

    assert config["RunAtLoad"] is True
    assert config["KeepAlive"] is True
    assert config["LimitLoadToSessionType"] == "Aqua"
    assert config["ProgramArguments"][0].endswith("inkypi-spotify-watcher")
    assert not config["StandardOutPath"].startswith("/tmp/")
    assert config["StandardErrorPath"] == config["StandardOutPath"]
