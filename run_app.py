import multiprocessing
from pathlib import Path
import sys


if __name__ == "__main__":
    multiprocessing.freeze_support()
    import streamlit.web.cli as stcli

    sys.argv = [
        "streamlit",
        "run",
        str(Path(__file__).resolve().with_name("st.py")),
        "--global.developmentMode=false",
        "--server.address=127.0.0.1",
        "--browser.serverAddress=127.0.0.1",
        "--server.fileWatcherType=none",
        "--server.showEmailPrompt=false",
        "--browser.gatherUsageStats=false",
        *sys.argv[1:],
    ]
    sys.exit(stcli.main())
