from typing import Protocol


class WikitextFacadeInterface(Protocol):
    def render_wikitext(self, tiddler=None, environ=None) -> str:
        """
        Take a :py:class:`tiddler <tiddlyweb.model.tiddler.Tiddler>`
        and render wikitext in ``tiddler.text`` to some kind of HTML format.
        """
        raise NotImplementedError
