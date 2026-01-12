"""CLI interface for path shortening."""

import sys
import click
from path_shorten.shortener import PathShortener, AbbreviationStrategy


@click.command()
@click.argument("paths", nargs=-1, type=str)
@click.option("-m", "--max-length", type=int, help="Maximum path length")
@click.option(
    "-s",
    "--strategy",
    type=click.Choice(["first", "vowel", "smart"]),
    default="first",
    help="Abbreviation strategy",
)
@click.option("-l", "--keep-leading", type=int, default=1, help="Keep N leading segments")
@click.option("-t", "--keep-trailing", type=int, default=2, help="Keep N trailing segments")
@click.option("--no-tilde", is_flag=True, help="Don't substitute home with ~")
@click.option("--color/--no-color", default=True, help="Colorize output")
@click.option("--stdin", is_flag=True, help="Read paths from stdin")
@click.version_option()
def main(
    paths: tuple[str, ...],
    max_length: int,
    strategy: str,
    keep_leading: int,
    keep_trailing: int,
    no_tilde: bool,
    color: bool,
    stdin: bool,
):
    """Shorten file paths for display in terminals."""
    strategy_map = {
        "first": AbbreviationStrategy.FIRST_LETTER,
        "vowel": AbbreviationStrategy.VOWEL_REMOVAL,
        "smart": AbbreviationStrategy.SMART,
    }

    shortener = PathShortener(
        max_length=max_length,
        strategy=strategy_map[strategy],
        keep_leading=keep_leading,
        keep_trailing=keep_trailing,
        use_tilde=not no_tilde,
    )

    input_paths = []
    if stdin:
        input_paths = [line.strip() for line in sys.stdin if line.strip()]
    else:
        input_paths = list(paths)

    if not input_paths:
        click.echo("Error: No paths provided", err=True)
        sys.exit(1)

    for path in input_paths:
        shortened = shortener.shorten(path)
        if color and shortened != path:
            click.echo(click.style(shortened, fg="green"))
        else:
            click.echo(shortened)


if __name__ == "__main__":
    main()
