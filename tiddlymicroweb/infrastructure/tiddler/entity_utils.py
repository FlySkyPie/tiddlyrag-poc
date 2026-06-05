from re import compile as re_compile

from datetime import UTC, datetime
from time import strptime


def unicode(input, encoding=None):
    return str(input)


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
