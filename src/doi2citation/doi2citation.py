"""
doi2citation - Generate a citation, suitable for social media, from a digital object identifier (DOI)
"""

import argparse

import crossref_commons.retrieval as retrieval


def get_doi_metadata(doi):
    """
    Retrieve metadata for a given DOI using Crossref API.
    
    Args:
        doi (str): The DOI identifier
        
    Returns:
        dict: The metadata for the DOI
    """
    try:
        metadata = retrieval.get_publication_as_json(doi)
        return metadata
    except Exception as e:
        print(f"Error retrieving DOI {doi}: {e}")
        return None


def get_citation(doi):
    # https://github.com/crossref/rest-api-doc/blob/master/api_format.md

    # Examples
    # doi = "https://doi.org/10.1002/sia.5065"
    # doi = "https://doi.org/10.1002/sia.2001"
    # doi = "https://doi.org/10.5281/zenodo.16872283"
    # doi = "https://doi.org/10.1021/acsnano.5c09165"


    metadata = get_doi_metadata(doi)

    if metadata:
        # Extract useful fields
        title = metadata.get('title', '')    # Crossref required
        journal = metadata.get('container-title', '')
        volume = metadata.get('volume', '')
        publication_date = metadata.get('issued', '')  # Crossref required
        pages = metadata.get('page', '')
        url = metadata.get('URL', '')  # Crossref required
        crossref_type = metadata.get('type', '')  # Crossref required

        title = title[0]
        if journal:
            journal = journal[0]
        year = publication_date['date-parts'][0][0]

        citation = f"\"{title}\""

        if journal:
            citation += f"\n{journal}"
            if volume and year and pages:
                citation += f", {volume} ({year}) {pages}"
            elif year:
                citation += f" ({year})"

        citation += f"\n{url}"
        citation += f"\n{crossref_type}"

        return citation


def main(doi: str | None = None) -> None:
    if doi is None:
        parser = argparse.ArgumentParser(description="Generate a citation from a DOI.")
        parser.add_argument("doi", help="DOI identifier or URL")
        doi = parser.parse_args().doi

    try:
        citation = get_citation(doi)
        print(citation)
    except Exception as e:
        print(f"Error retrieving DOI {doi}: {e}")


if __name__ == "__main__":
    main()
