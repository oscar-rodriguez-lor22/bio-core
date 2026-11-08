# marimo
marimo is a library that provides reactive Python notebook elements. Every marimo notebook is s tored as pure Python, executable as a script, and deployable an an app; while stored as Python, marimo notebooks also have native support for SQL.

## Running Notebooks
For creating and editing notebooks use:
```
marimo edit
```
in a terminal to start the marimo notebook server. From here you can create a new notebook or edit existing ones.

For running notebooks as apps use:
```
marimo run [notebook_name].py
```
to start a webserver that serves the notebook as an app in read-only mode, with code cells hidden.

Jupyter notebooks can also be converted to a marimo notebook using the marimo convert command:
```
marimo convert [JNotebook].ipynm > [mNotebook].py
```

marimo comes packaed with tutorials, a full list can be found by running the standalone tutorial command:
```
marimo tutorial
```
To start a tutorial use the tutorial command with an additional argument:
```
marimo tutorial [tutorial name]
```

## API Reference

### Markdown
```
marimo.md(text: str) -> Html
```
Takes in a string in markdown format and returns an Html object. Output the object as the last expression of a cell to render the markdown in your app.
One can interpolate Python values into markdown strings, for example using f-strings. Html objects and UI elements can be directly interpolated in a similar manner, for example:
```
text_input = marimo.ui.text()
md(f"Enter some text: {text_input}")
```
For other objects, like polts, use marimo's `as_html` method to embed them in markdown:
```
import matplotlib.pyplot as plt

plt.plot([1, 2])
axis = plt.gca()
md(f"Here's a plot: {mo.as_html(axis)}")
```
<br>

#### Latex
Enclose LaTeX in single '$' signs for inline math, and double '$$' for display math or square brackets for display math. (Use raw strings, prefixed with an "r", to use single backslashes.) For example:
```
mo.md(
    r'''
    The exponential function $f(x) = e^x$ can be represented as

    \[
        f(x) = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \ldots.
    \]
    '''
)
```
You can load LaTeX macros directly using `marimo.latex(r"...")` or from a file/url using `marimo.latex(filename=...)`
```
marimo.latex(text: str, *, filename: str) -> None
```
Loads LaTeX macros from a string, file, or URL. To load them directly from text:
```
import marimo as mo

mo.latex(r"\newcommand{\R}{\mathbb{R}}")
```
To load them from a file:
```
import marimo as mo

mo.latex(filename="macros.tex")
```
To load them from a URL:
```
import marimo as mo

mo.latex(filename="https://example.com/macros.tex")
```

<br>

#### Icons
mariom supports rendering icnos from [iconify](https://icon-sets.iconify.design/). When inside markdown, you can render an icon with the syntax `::iconset:icon-name::` for example  `::lucide:rocket::` or `::mdi:home::`. Beaware that although icons are supported within markdown, advanced configurations such as size, color, and rotation are not supported. For the advanced features, use `marimo.icon()`

```
icon(
    icon_name: str,
    *,
    size: int | None = None,
    color: str | None = None,
    inline: bool = True,
    flip: Literal[
        "horizontal", "vertical", "horizontal,vertical"
    ]
    | None = None,
    rotate: Literal["90deg", "180deg", "270deg"]
    | None = None,
    style: dict[str, str | int | float | None]
    | None = None,
) -> Html
```
Displays an icon. These icnonds are referenced by name from the iconify library. They are named in the format `icon-set:icon-name` e.g. `lucide:leaf`. Icons are lazily loaded from a CDN, so they will not be loaded when not connected to the internet. These can be used in buttions, tabs, and other UI elements. Ex:
```
mo.md(f"# {mo.icon('lucide:leaf')} Leaf")

mo.ui.button(
    label=f"{mo.icon('lucide:rocket')} Submit",
)
```

<br>

#### Tooltips
You can render a tooltip by adding the `data-tooltip` attribute to an element. 
```
mo.md(
    '''
    <div data-tooltip="This is a tooltip">Hover over me</div>
    '''
)
mo.ui.button(
    label='<div data-tooltip="This is a tooltip">Hover over me</div>'
)
```

<br>

#### Rendering Images
Images can be rendered from a local `public/` folder:
```
mo.md(
    '''
    <img src="public/image.png" width="100" />
    '''
)
```

### Inputs
marimo comes packaged with interactive UI elements that you can use to build notebooks and apps. These elements are available in `marimo.ui`.
- `marimo.ui.array`: create array inputs
- `marimo.ui.batch`: Batch operations
- `marimo.ui.button`: Create buttons
- `marimo.ui.chat`: Create chat interfaces
- `marimo.ui.checkbox`: Create checkboxes
- `marimo.ui.code_editor`: Create code editors
- `marimo.ui.dataframe`: Interactive dataframes
- `marimo.ui.data_explorer`: Explore data
- `marimo.ui.date`: Date picker
- `marimo.ui.datetime`: Date and time picker
- `marimo.ui.date_range`: Date range picker
- `marimo.ui.dictionary`: Dictionary inputs
- `marimo.ui.dropdown`: Create dropdowns
- `marimo.ui.file`: File uploads
- `marimo.ui.file_browser`: Browse files
- `marimo.ui.form`: Create forms
- `marimo.ui.matrix`: Interactive matrix/vector editor
- `marimo.ui.microphone`: Record audio
- `marimo.ui.multiselect`: Multiple selection
- `marimo.ui.number`: Number inputs
- `marimo.ui.radio`: Radio buttons
- `marimo.ui.range_slider`: Range sliders
- `marimo.ui.refresh`: Refresh buttons
- `marimo.ui.run_button`: Run buttons
- `marimo.ui.slider`: Create sliders
- `marimo.ui.switch`: Toggle switches
- `marimo.ui.tabs`: Tabbed interfaces
- `marimo.ui.table`: Interactive tables
- `marimo.ui.text`: Text inputs
- `marimo.ui.text_area`: Multiline text inputs

To use a UI element, assign it to a global variable and output it in a cell. When you interact with the frontend element, the Python object's value attribute is automatically updated, and all cells referencing that object automatically run with the element's latest value.

<br>

#### Integration
marimo can integrate with common visualization and widget libraries so you can build richer notebooks and apps without leaving the marimo reactive model. These integrations let you plug in familiar plotting and custom widget ecosystems while still working with marimo's reactive data flow.

- `marimo.ui.altair_chart`: Interactive Altair charts
- `marimo.ui.matplotlib`: Reactive Matplotlib plots
- `marimo.ui.plotly`: Interactive Plotly charts
- `marimo.ui.anywidget`: Custom widgets

### Layouts
marimo includes a set of higher-order layout helpers for arranging outputs in rows, columns, tabs, accordions, sidebars, and more.

- `marimo.hstack`: Arrange elements horizontally
- `marimo.vstack`: Arrange elements vertically
- `marimo.accordion`: Create collapsible sections
- `marimo.tabs`: Create tabbed interfaces
- `marimo.sidebar`: Create sidebars and side panels
- `marimo.carousel`: Create a slideshow or carousel
- `marimo.routes`: Create app-level routing and page switching
- `marimo.outline`: Display a table-of-contents style outline
- `marimo.stat`: Display summary/stat cards
- `marimo.json`: Render JSON-like structures

These layout functions are useful for building notebooks and apps that read well in both editor and app modes.

### Plotting
marimo works with most common plotting libraries, including Matplotlib, Plotly, Altair, and others. You can use them as normal Python plotting code, and marimo also provides reactive selection support for several libraries.

- `mo.ui.matplotlib`: Interactive Matplotlib plots with selectable regions
- `mo.ui.altair_chart`: Reactive Altair charts with selection support
- `mo.ui.plotly`: Reactive Plotly charts with selected points and ranges
- `mo.mpl.interactive`: Interactive matplotlib viewer with pan and zoom
- `marimo.mermaid`: Render Mermaid diagrams in notebooks

Use the library-specific API for chart selection and interactivity, while keeping cells reactive to output values.

### Media
Use these helpers to embed images, audio, PDFs, downloads, and plain text directly in outputs.

- `marimo.image`: Display images from files, URLs, or objects
- `marimo.image_compare`: Compare two images side by side
- `marimo.audio`: Play audio content
- `marimo.video`: Display and play video content
- `marimo.pdf`: Embed PDFs
- `marimo.download`: Create download links for files
- `marimo.plain_text`: Render plain text content

Most media helpers accept local paths, URLs, or file-like objects.

### Diagrams
marimo supports Mermaid diagrams for flow charts, graphs, and process diagrams.

- `marimo.mermaid`: Render a Mermaid diagram string as HTML output
- supports themes like `base`, `dark`, `default`, `forest`, and `neutral`
- supports custom `theme_variables` for styling diagrams

Example:
```python
import marimo as mo

diagram = """
flowchart LR
    A[Input] --> B[Process]
    B --> C[Output]
"""

mo.mermaid(diagram)
```

### Status
marimo includes status widgets for long-running work and loading states.

- `mo.status.progress_bar`: Show a progress bar while iterating over a collection
- `mo.status.spinner`: Show a loading spinner during work

These are especially useful for notebook operations that take time, such as downloads, model inference, or data processing.

### Outputs
marimo provides utilities for controlling and redirecting cell output, including programmatic updates and console capture.

- `mo.output.replace`: Replace a cell's current output
- `mo.output.append`: Append to the output stack
- `mo.output.clear`: Clear a cell's output
- `mo.output.replace_at_index`: Replace output at a specific index
- `mo.show_code`: Display the cell's code alongside its output
- `mo.output.clear_console`: Clear a cell's console area
- `mo.redirect_stdout`: Redirect `stdout` into the cell output area
- `mo.redirect_stderr`: Redirect `stderr` into the cell output area
- `mo.capture_stdout`: Capture printed output in a buffer
- `mo.capture_stderr`: Capture stderr output in a buffer

These utilities are useful when building interactive app-style outputs or debugging notebook behavior.

### Control Flow
marimo includes a few helpers for controlling execution and running background work.

- `mo.stop`: Stop a cell when a predicate is true
- `mo.Thread`: Thread subclass that integrates with the marimo frontend
- `mo.current_thread`: Get the current marimo thread object
- `mo.ui.run_button`: Trigger execution on demand
- `mo.ui.refresh`: Refresh or re-run cells periodically

This helps with validation gates, background tasks, and controlled execution in notebook apps.

### HTML
marimo exposes HTML helpers for embedding arbitrary markup and custom content.

- `mo.Html`: Wrap raw HTML for rendering as a notebook output
- `mo.as_html`: Convert Python objects to HTML for embedding in markdown or HTML
- `mo.iframe`: Render HTML in an isolated iframe for scripts or page-local styles

This is useful when you want a rich display or to combine notebook output with custom styling.

### Query Params
marimo apps can read and write URL query parameters, making it easy to keep UI state synchronized with the browser URL.

- `mo.query_params`: Access query parameters as a dictionary-like object
- values can be read and mutated directly
- changes are reflected in the app URL and other dependent cells can react automatically

This is useful for bookmarking, shareable notebook states, and linking directly to a view configuration.

### CLI Args
marimo notebooks can also access command-line arguments, especially when run as scripts or apps.

- `mo.cli_args`: Read command-line args as a dictionary-like object
- use alongside `argparse` or `simple-parsing` when you need structured argument parsing

For notebook apps, arguments after the `--` separator can be forwarded and accessed from Python.

### Caching
marimo includes cache utilities for expensive computations, either in memory or on disk.

- `mo.cache`: In-memory caching for function calls and code blocks
- `mo.lru_cache`: Bounded in-memory cache with LRU behavior
- `mo.persistent_cache`: Disk-backed cache for longer-lived state across runs

These are useful for expensive model inference, dataset processing, or repeated calculations while avoiding unnecessary reruns.

### State
Reactive state is an advanced feature and should generally be used only when built-in UI reactivity is not enough.

- `mo.state`: Create mutable reactive state with getter/setter functions
- useful for synchronizing multiple UI elements or introducing shared state
- prefer native UI reactivity when possible, because state can create harder-to-debug cycles

This is a more advanced pattern and is often unnecessary for standard marimo apps.

### App
marimo notebooks can also be treated as reusable app components or executed programmatically.

- `marimo.App`: Define a notebook as an app object
- `app.embed()`: Embed one notebook inside another notebook
- `app.run()`: Run a notebook programmatically and retrieve outputs and definitions
- `mo.app_meta()`: Access metadata such as theme and runtime mode

This makes it possible to build modular notebook apps and reuse notebook-defined logic from other notebooks or scripts.

### Cell
marimo cells can be executed independently and reused as reusable units of computation.

- `@app.cell`: Define notebook cells
- `Cell.run()`: Execute a named cell and return its output and definitions
- useful for testing notebook logic and composing notebooks from smaller units

This is especially helpful when you want to reuse the code in a cell outside the notebook UI.

### Watch
The watch utilities provide reactive behavior when files or directories change.

- `mo.watch.file(path)`: Reactively watch a specific file for changes
- `mo.watch.directory(path)`: Reactively watch a directory for added or removed files

These can be used to rebuild outputs or reload data automatically when external files change.

### Miscellaneous
The remaining marimo utilities cover helper functions and developer conveniences beyond the main categories.

- `mo.inspect`: Create rich object inspection views
- `mo.latex`: Load LaTeX macros
- `mo.icon`: Render icons from Iconify
- `mo.md`: Create markdown outputs
- `mo.as_html`: Embed values into markdown or HTML

These helpers round out marimo's API by making rich text, inspection, and display more ergonomic.

## Anywidget
Anywidget is a Python library and specification for creating custom Jupyter-compatible widgets. mariom supports anywidget, allowing you to import anywidget widgets or create your own custom widgets and use them in your notebooks and apps.
You casn use anywidgets ath others have built, directly in marimo. Here is an example using `drawdata`:
```
# pip install drawdata
from drawdata import ScatterWidget

# Don't forget to wrap the widget with marimo.ui.anywidget
widget = mo.ui.anywidget(ScatterWidget())

# In another cell, you can access the widget's value
widget.value

# You can also access the widget's specific properties
widget.data
widget.data_as_polarsF
```