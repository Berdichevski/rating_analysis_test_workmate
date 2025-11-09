import sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent / "src"))
# пришлось принудительно дописать src в начало пути, потому что
# при запуске из терминала Python не знает про папку src
# отсюда же и подчеркивания

from ratings.cli import main


if __name__ == "__main__":
    raise SystemExit(main())
