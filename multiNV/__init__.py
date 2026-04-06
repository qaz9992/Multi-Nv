from typing import Any, Callable, Self
from sys import argv
from pathlib import Path

class Software:
    def __init__(self, filename: str|None=None) -> None:
        if filename is None:
            self.filename = self.get_software_name()
        else:
            self.filename = filename
    def get_software_name(self, ret: bool=False) -> str|Self:
        path = Path(argv[0])
        path = path.resolve()
        path = path.name
        if ret:
            return path
        else:
            self.filename = path
            return self
    def remove_file_extension(self, filename: str|None=None) -> str:
        if filename is None:
            filename = self.filename
        return filename.rsplit('.', 1)[0]


class Name:
    g: dict[str, Callable] = {}
    def __init__(self, _name: str, main_func: Callable, default_func: Callable) -> None:
        self.g[_name] = main_func
        self.default_func = default_func
        return
    def add_name(self, _name: str, main_func: Callable) -> None:
        self.g[_name] = main_func
        return
    def __call__(self, *args, **kwargs) -> Any:
        res: Any = self.g.get(argv[0], self.default_func)(*args, **kwargs)
        return res

if __name__ == '__main__':
    print(get_software_name())