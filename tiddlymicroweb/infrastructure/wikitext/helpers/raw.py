"""
A default simple wikitext renderer which does not render the wikitext
but instead wraps it in ``pre`` tags.
"""

from tiddlymicroweb.domain.wikitext.protocols.helper import WikitextHelperInterface


class WikitextHelper(WikitextHelperInterface):
    def render(self, tiddler, environ) -> str:
        """
        Wrap HTML encoded wikitext with ``pre`` tags.
        """
        return "<pre>\n" + self._html_encode(tiddler.text) + "</pre>\n"

    def _html_encode(self, text: str) -> str:
        """
        Encode ``&``, ``<`` and ``>`` entities in ``text`` that will
        be used in or as HTML.
        """
        return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
