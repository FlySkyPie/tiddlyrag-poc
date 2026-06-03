from nest.core import Module

from .app_controller import AppController
from .app_service import AppService


@Module(
    imports=[],
    controllers=[AppController],
    providers=[AppService],
)
class AppModule:
    pass
