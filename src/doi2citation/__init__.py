def main(doi: str | None = None) -> None:
    from .doi2citation import main as citation_main

    citation_main(doi)
