import codecs
import os

class LockError(IOError):
    """
    This process was unable to get a lock.
    """

    pass


class FileUtilities:
    @staticmethod
    def write_lock(filename):
        """
        Create an advisory lock file based on ``filename``.

        This is primarily used by the :py:mod:`text store
        <tiddlyweb.stores.text>`.
        """

        lock_filename = FileUtilities._lock_filename(filename)

        if os.path.exists(lock_filename):
            pid = FileUtilities._read_lock_file(lock_filename)
            raise LockError("write lock for %s taken by %s" % (filename, pid))

        lock = open(lock_filename, "w")
        pid = os.getpid()
        lock.write(str(pid))
        lock.close()

    @staticmethod
    def write_unlock(filename):
        """
        Unlock the write lock associated with ``filename``.
        """
        lock_filename = FileUtilities._lock_filename(filename)
        os.unlink(lock_filename)

    @staticmethod
    def read_utf8_file(filename):
        """
        Read the ``UTF-8`` encoded file at ``filename`` and return unicode.

        Allow any exceptions to raise.
        """
        with codecs.open(filename, encoding="utf-8") as source_file:
            content = source_file.read()
        return content

    @staticmethod
    def write_utf8_file(filename, content):
        """
        Write the unicode string in ``content`` to a ``UTF-8`` encoded
        file named ``filename``.

        Allow any exceptions to raise.
        """
        dest_file = codecs.open(filename, "w", encoding="utf-8")
        dest_file.write(content)
        dest_file.close()

    @staticmethod
    def _lock_filename(filename):
        """
        Return the pathname of the lock to used with ``filename``.
        """
        pathname, basename = os.path.split(filename)
        lock_filename = os.path.join(pathname, ".%s" % basename)
        return lock_filename

    @staticmethod
    def _read_lock_file(lockfile):
        """
        Read the pid from the file named by ``lockfile``.
        """
        lock = open(lockfile, "r")
        pid = lock.read()
        lock.close()
        return pid
