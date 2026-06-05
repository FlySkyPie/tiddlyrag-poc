from fs.memoryfs import MemoryFS

from tiddlymicroweb.domain.store.protocol import StorageInterface

class MemTextStoreHelper(StorageInterface):
    mem_fs = MemoryFS()
    # TODO Implement methods