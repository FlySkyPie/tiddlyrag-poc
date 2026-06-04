
"""
Test the basics of bags.
"""

from .entity import BagEntity
from ..policy.entity import PolicyEntity

import pytest



def test_bag_create():
    """
    Confirm that Bag() requires a name argument.
    """
    with pytest.raises(TypeError):
        BagEntity()


def test_bag_name():
    """
    Confirm the bag gets its name right.
    """
    bag = BagEntity('foobag')
    assert bag.name == 'foobag'
    bag_repr = '%s' % bag
    assert 'foobag:<tiddlyweb.model.bag.Bag' in bag_repr


def test_bag_has_policy():
    """
    Confirm a created bag gets a policy.
    """
    bag = BagEntity('heartfelt')

    assert bag.name == 'heartfelt'
    assert type(bag.policy) == PolicyEntity


def test_bag_has_description():
    """
    Confirm a bag can set and use a description.
    """
    bag = BagEntity('hasbeen', desc='monkey puzzle')

    assert bag.name == 'hasbeen'
    assert bag.desc == 'monkey puzzle'

    bag.desc = 'collapsing sideburns'
    assert bag.desc == 'collapsing sideburns'
