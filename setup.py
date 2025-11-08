import subprocess
import sys
from pathlib import Path

venv_path = Path("venv")
python_executable = sys.executable

def create_venv():
	if not venv_path.exists():
		subprocess.check_call([python_executable, "-m", "venv", str(venv_path)])


def install_requirements():
	pip_path = venv_path / "bin" / "pip"
	subprocess.check_call([str(pip_path), "install", "-r", "requirements.txt"])

def main():
	create_venv()
	install_requirements()

if __name__ == "__main__":
	main()
