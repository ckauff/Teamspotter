"""Parsers classes."""

from rest_framework.parsers import BaseParser

from Bio import Medline


class PubmedParser(BaseParser):
    """Parse Pubmed data."""

    media_type = 'application/pubmed'

    def parse(self, stream, media_type=None, parser_context=None):
        """Return a a list of dictionaries from the Pubmed data."""

        return Medline.parse(stream)
