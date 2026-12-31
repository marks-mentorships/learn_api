"""api-learn: Learn APIs, one question at a time."""

import shutil
from pathlib import Path

import typer
from learn_engine import Course, Hooks, run

from cli.skill_map import render
from practice.server import PORTS, DesignError, make_server
from verifier.practice import PracticeVerifier

ROOT = Path(__file__).resolve().parent.parent


def clear_workspace(course: Course, yes: bool) -> None:
    """Old request logs would let the Postman exercises pass without a new request."""
    shutil.rmtree(course.root / "workspace", ignore_errors=True)


app = run(
    ROOT,
    name="api-learn",
    verifiers={"practice": PracticeVerifier},
    hooks=Hooks(reset_steps=[clear_workspace]),
    reset_warning="It also deletes workspace/: the request logs of the practice servers.",
    skip_note="Nothing later needs this file. Your skill map stays lower until you pass it.",
)


@app.command()
def serve(
    api: str = typer.Argument("homestay", help="homestay, cleaning, or the path of your own endpoint list."),
    port: int = typer.Option(0, help="Listen on this port and not on the usual one."),
) -> None:
    """Start a practice API. It prints every request it gets."""
    name = api if api in PORTS else "design"
    port = port or PORTS[name]
    try:
        server = make_server(api, port=port, log_file=ROOT / "workspace" / f"{name}.jsonl", show=True)
    except FileNotFoundError:
        problem = f"There is no file {api}. Start this from the course folder, with the path of your endpoint list."
    except DesignError as e:
        problem = str(e)
    except OSError as e:
        problem = f"Port {port} is not free ({e.strerror}). An older server may still run in another tab. Stop it there with Ctrl + C."
    else:
        typer.echo(f"The {name} API listens at http://127.0.0.1:{port}\n"
                   "Every request shows up here. Stop the server with Ctrl + C.\n")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            typer.echo("\nStopped.")
        return
    typer.echo(problem)
    raise typer.Exit(1)


@app.command(name="map")
def map_cmd() -> None:
    """Show your skill map: what you have proved so far, from 0 to 5."""
    typer.echo(render(ROOT))


if __name__ == "__main__":
    app()
