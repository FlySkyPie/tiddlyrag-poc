from re import compile as re_compile

from datetime import UTC, datetime
from time import strptime


def unicode(input, encoding=None):
    return str(input)

PSEUDO_BINARY_TYPES = [
    'application/javascript',
    'application/json',
    # TiddlyWiki5 Textual Data Dictionary
    'application/x-tiddler-dictionary'
]

class EntityUtils:
    @staticmethod
    def current_timestring():
        """
        Translate the current UTC time into a TiddlyWiki conformat timestring.
        """
        time_object = datetime.now(UTC)
        return unicode(time_object.strftime("%Y%m%d%H%M%S"))

    @staticmethod
    def timestring_to_datetime(timestring):
        """
        Turn a TiddlyWiki timestring into a datetime object.

        Will raise ValueError if the input is not a 12 or 14
        digit timestring.
        """
        try:
            timestring_datetime = datetime(*(strptime(timestring, "%Y%m%d%H%M")[0:6]))
        except ValueError:
            timestring_datetime = datetime(*(strptime(timestring, "%Y%m%d%H%M%S")[0:6]))
        return timestring_datetime

    @staticmethod
    def tags_list_to_string(tags):
        """
        Given a list of ``tags``, turn it into the canonical string representation
        (space-delimited, enclosing tags containing spaces in double brackets).
        """
        tag_string_list = []
        for tag in tags:
            if " " in tag:
                tag = "[[%s]]" % tag
            tag_string_list.append(tag)
        return " ".join(tag_string_list)

    @staticmethod
    def string_to_tags_list(string):
        """
        Given a string representing tags (space-delimited, tags containing spaces
        are enclosed in in double brackets), parse them into a list of tag strings.

        Duplicates are removed.
        """
        tags = []
        tag_matcher = re_compile(r"([^ \]\[]+)|(?:\[\[([^\]]+)\]\])")
        for match in tag_matcher.finditer(string):
            if match.group(2):
                tags.append(match.group(2))
            elif match.group(1):
                tags.append(match.group(1))

        return list(set(tags))

    @staticmethod
    def binary_tiddler(tiddler):
        """
        Test if a :py:class:`tiddler <tiddlyweb.model.tiddler.Tiddler>`
        represents binary content (e.g. an image).

        Return ``True`` if this Tiddler has a ``type`` which suggests the
        content of the tiddler is non-textual.
        """
        return (tiddler.type and tiddler.type != 'None'
                and not EntityUtils.pseudo_binary(tiddler.type))

    @staticmethod
    def pseudo_binary(content_type):
        """
        Test if a :py:class:`tiddler <tiddlyweb.model.tiddler.Tiddler>`
        represents textual content that should be treated as a pseudo-binary.

        A pseudo binary is defined as textual content for which (this) TiddlyWeb
        (instance) has no :py:class:`serialization
        <tiddlyweb.serializations.SerializationInterface>` or is not treated
        as :py:mod:`wikitext <tiddlyweb.wikitext>`. It is identified by a
        ``MIME`` type that looks like ``text``, ``json``, ``xml`` or
        ``javascript``.

        TiddlyWeb requires that such content be uploaded encoded as ``UTF-8``.
        """
        content_type = content_type.lower()
        return (content_type.startswith('text/')
                or content_type.endswith('+xml')
                or content_type.endswith('+json')
                or content_type in PSEUDO_BINARY_TYPES)

    @staticmethod
    def renderable(tiddler, environ=None):
        """
        Return ``True`` if the provided :py:class:`tiddler's
        <tiddlyweb.model.tiddler.Tiddler>` ``type`` is one that can be
        rendered to HTML by the :py:mod:`wikitext <tiddlyweb.wikitext>`
        rendering subsystem.
        """
        if not environ:
            environ = {}
        return (not tiddler.type
                or tiddler.type == 'None'
                or tiddler.type
                    in environ.get('tiddlyweb.config', {}).get(
                        'wikitext.type_render_map', []))