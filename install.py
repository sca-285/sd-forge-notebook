"""markdown-it-py draws the Markdown preview. Gradio 3 and 4 bring it along; Gradio 6
only pulls it in through other packages, so make sure it is there."""

import launch

if not launch.is_installed("markdown_it"):
    launch.run_pip("install markdown-it-py", "markdown-it-py for the Notebook preview")
