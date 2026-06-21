from ocelescope import OCEL, DotVis, Plugin, PluginInput, Resource, plugin_method
from pydantic import Field

from .util import mine_totem, totem_to_dot


class TotemResource(Resource):
    label = "TOTeM (DOT)"
    description = "A Temporal Object Type Model rendered as a Graphviz DOT graph"

    edges: list[tuple[str, str, str, str, str, str, str, str]]

    def visualize(self) -> DotVis:
        return DotVis.from_graphviz(totem_to_dot(self.edges), layout_engine="neato")


class MineInput(PluginInput):
    tau: float = Field(title="tau", gt=0, le=1, default=0.9)


class Totem(Plugin):
    label = "TOTeM (DOT)"
    description = (
        "Generate Temporal Object Type Models (TOTeM) to uncover type-level temporal and cardinality relations"
        " in event logs, rendered as a Graphviz DOT visualization"
    )
    version = "1.3"

    @plugin_method(label="Discover TOTeM (DOT)", description="Discovers a Temporal Object Type Model as a DOT graph")
    def mine_totem(self, ocel: OCEL, input: MineInput) -> TotemResource:
        edges = mine_totem(ocel.ocel, input.tau)
        return TotemResource(edges=edges)
