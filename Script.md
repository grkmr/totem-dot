# DEMO VIDEO

## Plan

1. Short intro sentence about the tool
2. Show how to start the tool
3. Import/Export of Logs
4. Log Overview
5. Model Discovery
6. Filtering Functionality
7. Plugins

## Script

### Tool in general

#### Step 1: Intro Sentence

- **Hi and welcome to this short demo video on Ocelescope.**

#### Step 2: How to start the tool

- *Start at the project page and show the docker-compose script*
- **Ocelescope runs with Docker using the docker-compose script from the project page.**
- *Use the link from the project page and open Ocelescope*
- **Once started, Ocelescope is available in the web browser.**

#### Step 3: Import and export of OCEL logs

- **Ocelescope works with object-centric event logs.**
- **OCELs can be uploaded in all currently proposed exchange formats.**
- *Open the file explorer and drag three logs in different exchange formats into Ocelescope*
- **In addition, case-centric event logs can also be uploaded in the standard XES format.**
- **In that case, Ocelescope treats them as flat event logs.**
- **All of these logs can also be exported again in common OCEL exchange formats.**
- *Export log*
- **Logs can also be exported as flattened case-centric event logs.**

#### Step 4: Log overview

- **Once uploaded, the logs can be explored with Ocelescope’s base functionality.**
- *Open Log Overview with Order Management selected, since it has both event and object attributes*
- **For example, the Log Overview gives general information about the selected log.**
- **It shows, for instance, the attributes and frequencies of events and objects.**
- *Scroll down*
- **Ocelescope can also work with multiple OCELs at the same time.**
- *Change the current OCEL in the Log Overview to Container Logistics*
- **This makes it easy to switch between logs during the analysis.**

#### Step 5: Model discovery

- **Another base feature of Ocelescope is the discovery of object-centric process models.**
- *Go to Model Discovery and select the Inductive Miner*
- **This allows, for example, the mining of object-centric Petri nets.**
- *Change Petri object frequency to 10*
- **The discovered models can then be exported, for example as an image.**
- *Export as PNG and maybe show it*

#### Step 6: Log filtering

- **Ocelescope also allows the filtering of OCELs through interactive user interfaces.**
- *Leave the session, load the Container Logistics log, and go to the filter view*
- **For example, activities can be selected for inclusion.**
- *Select the top 4 activities of Container Logistics*
- **The resulting log can then be used like any other log in Ocelescope’s base functionality.**
- *Show Log Overview*
- **All filters in Ocelescope are also reversible.**
- *Reverse filter and show Log Overview again*

### Plugins

*Open the project page*

#### Step 1: Intro sentence

- **Ocelescope also allows the execution of plugins.**
- *Drag an example plugin into Ocelescope and run it briefly*
- **This allows researchers to turn Python scripts into plugins that can be loaded dynamically and run inside the Ocelescope environment.**
- **Plugins are a lightweight way to wrap research prototypes with minimal effort.**
- **Writing plugins is documented on the project page, which also provides a template as a starting point.**
- **Let’s look at a practical example. Imagine you wrote a discovery function for a process model and also created a Graphviz visualization for it during experimentation.**
- *Show `notebooks/building_totem_step_by_step.ipynb` in a notebook*
- **Using the plugin template as a starting point, we can now wrap this prototype into a runnable plugin for Ocelescope.**
- *Clone the plugin template, run `uv sync`, and go to `plugin.py`*
- **Plugins in Ocelescope are written as Python classes.**
- **Metadata such as a title or description can be defined as class variables.**
- *Rename the metadata*  
  - label: **ToTEM**
  - description: **Generate Temporal Object Type Models (TOTeM) to uncover type-level temporal and cardinality relations in event logs, rendered as a Graphviz DOT visualization**
- **Plugin results can also be defined using Python classes.**
- **Our utility mines the process model as a tuple of strings, which we can add as a class attribute.**
- *Rename Resource*

```python
from ocelescope import DotVis, Resource

from ..util import totem_to_dot

class Totem(Resource):
    label = "TOTeM (DOT)"
    description = "A Temporal Object Type Model rendered as a Graphviz DOT graph"

    edges: list[tuple[str, str, str, str, str, str, str, str]]
```

- **We can also reuse our visualization function so the result can be shown directly in the Ocelescope interface:**

```python
def visualize(self) -> DotVis:
    return DotVis.from_graphviz(totem_to_dot(self.edges), layout_engine="neato")
```

- **This resource can then be used in our plugin.**
- **Process mining functionality can be added to plugins using Python class functions.**
- **These functions can take any number of OCELs and other resources as input, and they can return resources or OCELs as output.**
- *Rewrite the function:*

```python
@plugin_method(label="Discover TOTeM (DOT)", description="Discovers a Temporal Object Type Model as a DOT graph")
def mine_totem(
    self,
    ocel: OCEL,
) -> TotemResource:
    edges = mine_totem(ocel.ocel)
    return Totem(edges=edges)
```

- **In addition, another input class can be defined.**
- **In this example, we use a value between 0 and 1 for filtering out noise.**

```python
class MineInput(PluginInput):
    tau: float = Field(title="tau", gt=0, le=1, default=0.9)
```

```python
@plugin_method(label="Discover TOTeM (DOT)", description="Discovers a Temporal Object Type Model as a DOT graph")
def mine_totem(self, ocel: OCEL, input: MineInput) -> TotemResource:
    edges = mine_totem(ocel.ocel, input.tau)
    return TotemResource(edges=edges)
```

- **We can now package this plugin using a script shipped with the Ocelescope package.**

```bash
uv run ocelescope build
```

- **This build can then be imported into a running Ocelescope instance by dragging it into the plugin interface.**
- *Go back to Ocelescope and import the built plugin*
- **Our plugin function can now be run.**
- **The OCEL parameter automatically creates an input field populated with OCELs from the current session.**
- **Our input class also creates an input field in the interface.**
- **We can now run the plugin.**
- *Inspect the produced result*
- **We can inspect the result directly in Ocelescope.**
- **Or we can export it from the tool.**
