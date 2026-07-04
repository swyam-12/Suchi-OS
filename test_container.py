from core.container import ServiceContainer

container = ServiceContainer()

container.register("name", "Suchi OS")

print(container.resolve("name"))
