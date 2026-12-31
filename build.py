"""Build the desktop app without bundling local records or credential files."""

from pathlib import Path

import PyInstaller.__main__


ROOT = Path(__file__).resolve().parent


def build():
    PyInstaller.__main__.run([
        str(ROOT / "run_app.py"),
        "--name=THU-Food-Summary",
        "--onefile",
        "--noconfirm",
        "--distpath", str(ROOT / "dist"),
        "--workpath", str(ROOT / "build"),
        "--specpath", str(ROOT / "build"),
        "--paths", str(ROOT),
        # Streamlit runs the script from disk. Analyze its imports as well.
        "--add-data", f"{ROOT / 'st.py'}:.",
        "--add-data", f"{ROOT / 'utils' / 'styles.css'}:utils",
        "--hidden-import=st",
        "--collect-data=streamlit",
        "--copy-metadata=streamlit",
        # Streamlit injects this import into the script at runtime.
        "--hidden-import=streamlit.runtime.scriptrunner.magic_funcs",
        "--hidden-import=matplotlib.backends.backend_svg",
        # Only the standalone analyze_patterns helper uses scikit-learn.
        "--exclude-module=sklearn",
        "--exclude-module=scipy",
        "--exclude-module=tkinter",
    ])


if __name__ == "__main__":
    build()
