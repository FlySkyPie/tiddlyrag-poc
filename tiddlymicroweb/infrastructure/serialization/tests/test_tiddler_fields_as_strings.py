"""
Make sure that tiddler fields which are not strings
are stringified, otherwise, the text serialization will
assplode.
"""
from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.models.tiddler import TiddlerModel
from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ..facade import SerializationFacade
from ..helpers.text import TextSerialization


def test_float_field():
    tiddler = TiddlerModel(title='foo', bag='bar')
    tiddler.fields['float'] = 100.5

    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    serializer.object = tiddler
    assert '100.5' in '%s' % serializer
