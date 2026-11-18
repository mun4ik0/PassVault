from pathlib import Path
def load_qss(qss_path : Path) -> str:
    qss = ""
    if qss_path.is_file():
        try:
            with open(str(qss_path),'r',encoding='utf-8') as stylesheet:
                qss = stylesheet.read()
            return qss
        except OSError:
            raise OSError("Failed to load stylesheet")
    else:
        raise FileNotFoundError("Stylesheet file not found")
