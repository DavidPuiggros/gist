import time

import typer
from rich.console import Console
from rich.progress import Progress

app = typer.Typer()


@app.command()
def run(
    times: int = 10,
    lower_bound: int = 0,
    upper_bound: int = 100,
    sleep_time: float = 0.001,
) -> None:
    """Run batch command."""
    console = Console()
    console.log(f"{times=}")
    console.log(f"{(lower_bound, upper_bound)=}")
    iterations = 0

    with Progress(auto_refresh=False) as progress:
        task1 = progress.add_task("[blue]Outer loop progress...", total=times)

        for r in range(1, times + 1):
            task2 = progress.add_task(
                "[green]Inner loop progress...",
                total=upper_bound - lower_bound,
            )

            for i in range(lower_bound, upper_bound):
                if i % 20 == 0:
                    progress.update(task2, advance=20)
                    progress.refresh()
                time.sleep(sleep_time)
                iterations += 1

            progress.update(task1, advance=1, description=f"[blue]Processing {r}")
            progress.refresh()
            progress.remove_task(task2)

    console.log(f"{iterations=}")


if __name__ == "__main__":
    app()
