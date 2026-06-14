import pytest

import os.path

from Bio import Medline
from  api import myPubMedQueryForD3js


@pytest.fixture
def fixtures_path():
	return os.path.split(os.path.realpath(__file__))[0]

@pytest.fixture
def sample_data(fixtures_path):
	data = {}
	

	for data_file in [
		os.path.join(fixtures_path, 'fixtures/an_tang.pubmed'),
	]:
		with open(data_file, 'r') as f:
			data[os.path.basename(data_file)] = list(Medline.parse(f.read()))

	return data


def test_parse_data(sample_data):
	for _, records in sample_data.items():
		graph = myPubMedQueryForD3js.computeTeamLeaderGraph(records)	
