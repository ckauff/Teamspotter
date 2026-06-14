var csrfSafeMethod = function(method) {
    // these HTTP methods do not require CSRF protection
    return (/^(GET|HEAD|OPTIONS|TRACE)$/.test(method));
}

$.ajaxSetup({
    beforeSend: function(xhr, settings) {
        if (!csrfSafeMethod(settings.type) && !this.crossDomain) {
            xhr.setRequestHeader("X-CSRFToken", $.cookie('csrftoken'));
        }
    }
});

/**
 * \brief Perform a term-search.
 * \param term The term to search for.
 * \param callback The function to call when the result become available.
 * \return A list of ids.
 */
var esearch = function(term, callback) {
	var esearch_paged = function(limit, offset, callback) {
		var urlBase = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?'
		var params = $.param({
			'db': 'pubmed',
			'retmode': 'json',
			'term': term + "[Full Author Name]",
			'retmax': limit,
			'retstart': offset
		});

		$.get(urlBase + params, callback);
		//$.POST(urlBase + params, callback);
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
		var urlBase = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?'
		var params = $.param({
			'db': 'pubmed',
			'retmode': 'text',
			'report': 'medline',
			'id': uid_list.join(),
			'retmax': limit,
			'retstart': offset
		});

		$.get(urlBase + params, callback);
		//$.POST(urlBase + params, callback);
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

var getAuthorData = function(medlineText, callback) {
	$.ajax({
		url: '/get_visualization_data/',
		type: 'POST',
		data: medlineText,
		contentType: 'application/pubmed',
		dataType: 'json',
		success: function (records) {
			callback(records);
		}
	});
};

$(function() {
	var starGraph = $('#starGraphDiv').starGraph();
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
					console.log(records);
					getAuthorData(records, function(graphData) {
						$('#resultSpinner').slideUp();

						starGraph.setGraphData(graphData, function (userName) {
							authorNameInput.val(userName);
							// pubTitle.val("Publications with " + userName);
						});
					});
				})
			} else {
				$('#noResults').show();
				$('#resultSpinner').slideUp();
			}       
		});
	});
});
