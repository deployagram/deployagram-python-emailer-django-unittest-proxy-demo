import threading
import unittest
from wsgiref.simple_server import WSGIRequestHandler, make_server

from emailer_project.wsgi import application


class QuietHandler(WSGIRequestHandler):
    def log_message(self, *args):
        pass


class EmailerTestCase(unittest.TestCase):
    """Given the Emailer is running: serves it on a free local port for the tests of one class."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.server = make_server("127.0.0.1", 0, application, handler_class=QuietHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()
        super().tearDownClass()

    @property
    def emailer_url(self):
        return f"http://127.0.0.1:{self.server.server_port}"
