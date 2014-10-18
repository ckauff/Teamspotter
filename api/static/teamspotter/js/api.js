/**
 * \brief Perform a term-search.
 * \param term The term to search for.
 * \param callback The function to call when the result become available.
 * \return A list of ids.
 */
var esearch = function(term, callback) {
	var esearch_paged = function(limit, offset, callback) {
		var urlBase = 'http://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?'
		var params = $.param({
			'db': 'pubmed',
			'retmode': 'json',
			'term': term,
			'retmax': limit,
			'retstart': offset
		});

		$.get(urlBase + params, callback);
	};

	var result = [];
	var limit = 1000;

	var inner_callback = function(data) {
		result = result.concat(data.esearchresult.idlist);

		if (result.length < data.esearchresult.count) {
			esearch_paged(limit, result.length, inner_callback);
		} else {
			callback(result);
		}
	};

	esearch_paged(limit, result.length, inner_callback);
};

$(function() {
	$('#resultDiv').hide();
	$('#resultSpinner').hide();
	$('#resultSpinner').spin();

	$('#searchAuthorForm').submit(function(event) {
		event.preventDefault();

		$('#resultSpinner').slideDown();

		var authorNameInput = $('#authorNameInput');

		esearch(authorNameInput.val(), function(data) {
			$('#resultPre').text(data);
			$('#resultSpinner').slideUp();
			$('#resultDiv').slideDown();
		});
	});
});
