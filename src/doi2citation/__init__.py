def main(doi: str | None = None) -> str:
    from .doi2citation import main as citation_main

    return citation_main(doi)


def cli() -> None:
    main()
