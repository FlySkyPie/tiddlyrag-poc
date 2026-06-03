from nest.core import PyNestFactory

from .application.app.app_module import AppModule

app = PyNestFactory.create(
    AppModule,
    description="This is my PyNest app.",
    title="PyNest Application",
    version="1.0.0",
    debug=True,
)

app = app.get_server()
