from typing import Protocol
from abc import abstractmethod


class IndexerProtocol(Protocol):
    @abstractmethod
    def index_query(self, environ, **kwords):
        raise NotImplementedError
