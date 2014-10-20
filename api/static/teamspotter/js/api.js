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
			'term': term + "[author]",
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

var efetch = function(uid_list, callback) {
	var efetch_paged = function(limit, offset, callback) {
		var urlBase = 'http://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?'
		var params = $.param({
			'db': 'pubmed',
			'retmode': 'text',
			'report': 'medline',
			'id': uid_list.join(),
			'retmax': limit,
			'retstart': offset
		});

		$.get(urlBase + params, callback);
	};

	var result = "";
	var count = 0;
	var limit = 500;

	var inner_callback = function(data) {
		count += limit;
		result = result.concat(data);

		if (count < uid_list.length) {
			efetch_paged(limit, count, inner_callback);
		} else {
			callback(result);
		}
	};

	efetch_paged(limit, count, inner_callback);
};

$(function() {
	$('#resultDiv').hide();
	$('#noResults').hide();
	$('#resultSpinner').hide();
	$('#resultSpinner').spin();

	$('#searchAuthorForm').submit(function(event) {
		event.preventDefault();
		$('#noResults').hide();

		$('#resultSpinner').slideDown();

		var authorNameInput = $('#authorNameInput');

		esearch(authorNameInput.val(), function(data) {
			if (data.length !== 0) {
				efetch(data, function(records) {
					$('#resultPre').text(records);
					$('#resultSpinner').slideUp();
					$('#resultDiv').slideDown();
				})
			} else {
				$('#noResults').show();
				$('#resultSpinner').slideUp();
			}       
		});
	});
});
