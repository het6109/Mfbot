"""
Automatic discovery of AI tools.
"""

import inspect
import pkgutil
import importlib

from agent.runtime.base_tool import BaseTool


def load_tools():

    tools = []

    import agent.tools

    for _, module_name, _ in pkgutil.iter_modules(
        agent.tools.__path__
    ):

        module = importlib.import_module(
            f"agent.tools.{module_name}"
        )

        for _, obj in inspect.getmembers(
            module,
            inspect.isclass,
        ):

            if (
                issubclass(obj, BaseTool)
                and obj is not BaseTool
            ):

                tools.append(
                    obj()
                )

    return tools