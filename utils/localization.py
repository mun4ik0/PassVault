import locale
import json
from pathlib import Path


class Localizator:
    def __init__(self):
        self._all_locales: dict[str,dict[str,dict[str,str]]] = {}
        self._locale: dict[str,dict[str,str]] = {}
        self._common_locale: dict[str, str] = {}

    def get_locale(self, force_lang: str | None = None) -> None:
        if not self._all_locales:
            return

        default_lang = "en" if "en" in self._all_locales else next(iter(self._all_locales))
        lang_code = default_lang

        if force_lang and force_lang in self._all_locales:
            lang_code = force_lang
        else:
            locale.setlocale(locale.LC_ALL, "")
            _lang, _ = locale.getlocale()
            if _lang:
                detected = _lang.replace("-", "_").split("_")[0][:2].lower()
                if detected in self._all_locales:
                    lang_code = detected

        self._locale = self._all_locales.get(lang_code, {})
        self._common_locale = self._locale.get("common", {})

    def load_locale(
            self,
            locales_path: Path
    ) -> bool:
        if locales_path.is_file():
            try:
                with open(locales_path, 'r', encoding='utf-8') as locales_file:
                    self._all_locales = json.load(locales_file)
                    return True
            except (OSError, json.JSONDecodeError):
                return False
        return False

    def getitem(
            self,
            menu: str
    ) -> dict:
        return self._locale.get(menu, {"None": "None"})

    def common(
            self,
            key: str
    ) -> str:
        return self._common_locale.get(key, "System replica not found in locale file")


loc = Localizator()
