from unittest.mock import MagicMock
import simplejson
import pytest

from tiddlymicroweb.domain.protocols.url_helper import UrlHelperInterface
from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ...tiddler.entity import TiddlerEntity
from ..facade import SerializationFacade
from ..helpers.json import JsonSerialization
from ...wikitext.facade import WikitextFacade
from ...wikitext.helpers.raw import WikitextHelper
from ...bag.entity import BagEntity
from ...store.facade import StoreFacade
from ...store.helpers.mem_text import MemTextStoreHelper
from ...serialization.helpers.text import TextSerialization

config = {
    "server_host": {"scheme": "http", "host": "0.0.0.0", "port": "8080"},
    "wikitext.default_renderer": "raw",
    "wikitext.type_render_map": {},
}


def test_json_perms():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)

    bag = BagEntity("permstest")
    store.put(bag)

    url_helper = MagicMock(spec=UrlHelperInterface)
    url_helper.tiddler_url.return_value = (
        "http://0.0.0.0:8080/bags/permstest/tiddlers/permstest"
    )
    wikitext = WikitextFacade(WikitextHelper())
    json_helper = JsonSerialization(
        wikitext,
        url_helper,
        environ={
            "tiddlyweb.usersign": {"name": "bang", "roles": []},
            "tiddlyweb.config": config,
        },
    )
    json_serializer = SerializationFacade(json_helper)

    tiddler = TiddlerEntity("permstest", "permstest")
    tiddler.text = "permstest"
    store.put(tiddler)
    tiddler.store = store

    json_serializer.object = tiddler
    string = json_serializer.to_string()

    info = simplejson.loads(string)

    assert info["title"] == "permstest"
    assert info["text"] == "permstest"
    assert info["permissions"] == ["read", "write", "create", "delete"]
