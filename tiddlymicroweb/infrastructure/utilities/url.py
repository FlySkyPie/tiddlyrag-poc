from urllib.parse import quote, unquote


class UrlUtilities:
    @staticmethod
    def encode_name(name: str) -> str:
        """
        Encode a unicode value as utf-8 and then URL encode that
        string. Use for entity titles in URLs.
        """
        return quote(name.encode("utf-8"), safe=".!~*'()")

    @staticmethod
    def html_encode(text: str):
        """
        Encode ``&``, ``<`` and ``>`` entities in ``text`` that will
        be used in or as HTML.
        """
        return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    @staticmethod
    def escape_attribute_value(text: str):
        """
        Escape common HTML character entities, including double quotes
        in attribute values

        This assumes values are enclosed in double quotes (key="value").
        """
        try:
            return UrlUtilities.html_encode(text).replace('"', "&quot;")
        except AttributeError:  # value might be None
            return text
