from typing import Protocol


class WikitextHelperInterface(Protocol):
    def render(self, tiddler, environ) -> str:
        raise NotImplementedError
