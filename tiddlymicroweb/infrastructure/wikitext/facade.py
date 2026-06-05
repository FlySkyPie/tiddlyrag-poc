"""
Functions for rendering any :py:class:`tiddler
<tiddlyweb.model.tiddler.Tiddler>` that has been identified as wikitext
into the rendered form (usually HTML) of that wikitext.

Wikitext rendering is engaged when a tiddler is requested via a
``GET``, when the negotiated media-type of the request is html,
and when ``tiddler.type`` is either ``None`` or in the keys of the
dictionary associated with the
:py:mod:`tiddlyweb.config['wikitext.type_render_map'] <tiddlyweb.config>`.

When ``tiddler.type`` is ``None``, the renderer named in
``tiddlyweb.config['wiktext.default_renderer']`` is used. This is
either a module in the :py:mod:`tiddlyweb.wikitext` package,
or a module on ``sys.path``.

When ``tiddler.type`` is something other than ``None``, the renderer is
determined by looking up the type in
``tiddlyweb.config['wikitext.type_render_map']``. The found value is a
module of the same type described above.

The renderer module has a function ``render``.
"""

from tiddlymicroweb.domain.wikitext.protocols.facade import WikitextFacadeInterface
from tiddlymicroweb.domain.wikitext.protocols.helper import WikitextHelperInterface


class WikitextFacade(WikitextFacadeInterface):

    def __init__(self, helper: WikitextHelperInterface) -> None:
        super().__init__()
        self.helper = helper

    def render_wikitext(self, tiddler=None, environ=None):
        """
        Take a :py:class:`tiddler <tiddlyweb.model.tiddler.Tiddler>`
        and render wikitext in ``tiddler.text`` to some kind of HTML format.
        """

        return self.helper.render(tiddler, environ)
