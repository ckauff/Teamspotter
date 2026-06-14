var starGraph = function(userOptions) {
	var options = $.extend(true, {
		width: 700,
		height: 700
	}, userOptions);

	var graph = {};

	graph.width = options.width;
	graph.height = options.height;
	var middleWidth = graph.width / 2;
	var middleHeight = graph.height / 2;

	graph.rOrbit = 50;
	graph.rSatellit = 15;
	graph.rLabel = 10;
	graph.offset = graph.rSatellit + 5;
	graph.loopSteps = 0;
	graph.previousIdx = 0;
	graph.dataPop = true;
	graph.txtw = [];
	graph.rooTxtW = [];
	graph.maxTxtWidth = 0;
	graph.stroleLine = 3;
	graph.colorRoot = "steelblue";
    //graph.colorRoot = "magenta";
	graph.colorColla = "#E44424";
	graph.listOpacity = [];
	graph.nameAU = [];
	graph.textArrayRoot = [];
	graph.dataset = [];
	graph.circleOpacity = [];
	graph.opacityValue = {1: 1.0, 0: 0.2};
	graph.txtAuthors = [];
	graph.txtSatellit = [];
	graph.txtLabel = [];
	graph.opacityCopy = [];
	graph.hueColl = 0;
	graph.hueMentor = 120;
	graph.titleList = [];
	graph.listPubPerAU = [];
	graph.timerScale = d3.scale.linear().domain([0,graph.nbSatellit]).rangeRound([500,2000]);
	graph.colorScale = d3.scale.linear().domain([0,360]).rangeRound([0,255]);
	graph.gradiantColor = d3.scale.linear().domain([0,360]).range([0,1]);

	this.addClass("star-graph");

	var svg = d3.select(this[0]).append("svg");
	svg.attr("width", options.width);
	svg.attr("height", options.height);

	this.setGraphData = function(jsonData, userClickCallback) {
		if (graph.graphRoot) {
			graph.graphRoot.remove();
		}

		graph.graphRoot = svg.append("g").attr("transform", "translate(" + middleWidth + "," + middleHeight + ")");
		displayStarGraph(graph, jsonData, userClickCallback);
	};

	return this;
}
	
var displayStarGraph = function(graph, jsonData, userClickCallback) {
	initDataset(graph, jsonData)

	// Create a Background circle (decorative).
	var backCircle = graph.graphRoot.append("circle")
		.attr("cx", 0)
		.attr("cy", 0)
		.attr("fill", "#EEE")
//		.attr("fill-opacity", 0.3)
//		.attr("stroke", graph.colorRoot);
//		.attr("stroke-width", 3)

	// Create Circle elements as Root (Root Author symbol).
	var rootCircle = graph.graphRoot.append("circle")
		.attr("cx", 0)
		.attr("cy", 0)
		.attr("fill", graph.colorRoot)
//		.attr("fill-opacity", 0.3)
		.attr("stroke", graph.colorRoot)
		.on("mouseover", function(d) { d3.select(this).attr("fill", "cyan") })
// 		.attr("r", 15); })
		.on("mouseout", function(d) { d3.select(this).attr("fill",graph.colorRoot) })
		.on("click", function(d) {  console.log("root clicked.... :" + rRoot)  
				graph.circleOpacity = d3.range(graph.dataset.length).map(function() {return 1.0})
				resetOpacity(graph)
				if (graph.listPubPerAU != '') {
					printPubList(graph, d3.range(graph.titleList.length))
                   // printPubList(d3.range(graph.titleList.length).map(function(i) {return i}))
				}
			var ele = document.getElementById("pub_list_title");
      		ele.innerHTML = "All Publications of  <b>"+ graph.globalInfo.rootName+"</b>";
		});
//		.attr("stroke-width", 3)

	//Create Text elements for root element (leader Author Name)					
	var	textNode = graph.graphRoot.selectAll("text")
		.data(graph.textArrayRoot)
		.enter()
		.append("text")
		.attr("fill", "white")
    	.attr("x", 0)
    	.attr("y", 0)
//    	.attr("dy", "0.35em")
    	.attr("dy", function(d,i) { return -0.2 + i + "em"})
    	.attr("text-anchor", "middle")
    	.style("font", "12 16px Helvetica Neue")
        .attr("font-size", "14px")
    	.style("pointer-events","none")
    	.text(function(d) { return d})
    	.each(function(d,i) {
    		graph.rooTxtW[i] = this.getBBox().width
    		console.log(graph.rooTxtW[i]);
    		});

	var rRoot = Math.max.apply(null, graph.rooTxtW)/2 + 8
	// the root circle r is sized to the text length
	rootCircle.attr("r", rRoot)

	console.log(textNode);
			
	graph.ga = graph.graphRoot.append("g")
    	.attr("class", "a axis")
  		.selectAll("g.author")
    	.data(graph.dataset)
  		.enter().append("g")
  		.attr("class", "author")
    	.attr("transform", function(d) { return "rotate(" + -d[2] + ")"; });

	var markerColor = [["arrow","red"],["arrow2","orange"]]

	// define Arrow markers 
	graph.ga.append("svg:defs").selectAll("marker")
// 		.data(["arrow"])
		.data(markerColor)
  		.enter().append("svg:marker")
    	.attr("id", function(d) { return d[0] })
    	.attr("fill", function(d) { return d[1] })
    	.attr("markerUnits", "userSpaceOnUse")
    	.attr("viewBox", "0 -5 10 10")
    	.attr("refX", 10)
    	.attr("refY", 0)
    	.attr("markerWidth", 10)
    	.attr("markerHeight", 10)
    	.attr("orient", "auto")
    	.append("svg:path")
    	.attr("d", "M0,0L10,-5L10,5L0,0");
//    	.attr("stroke-width", "1.3px");

	graph.ga.append("svg:defs").selectAll("marker")
    	.data(["arrow3"])
  		.enter().append("svg:marker")
    	.attr("id", String)
      	.attr("fill", graph.colorRoot)
	   	.attr("markerUnits", "userSpaceOnUse")
    	.attr("viewBox", "0 -5 10 10")
    	.attr("refX", 0)
    	.attr("refY", 0)
    	.attr("markerWidth", 10)
    	.attr("markerHeight", 10)
    	.attr("orient", "auto")
    	.append("svg:path")
    	.attr("d", "M0,-5L10,0L0,5L0,0");
//     	.attr("stroke-width", "1.3px")

	 	graph.txtSatellit = graph.graphRoot.selectAll("g.author")
		.append("text")
    	.text(function(d,i) { return graph.nameAU[d[3]] })
		.attr("font-family", "sans-serif")
		.attr("font-size", "12px");

	// find the longuest text from Author Names			  
	graph.txtSatellit.each( function(d,i) {
    	graph.txtw[i] = this.getBBox().width
    	console.log(this.getBBox().width);
		});
    			
	graph.maxTxtWidth = Math.max.apply(null, graph.txtw) + 5
	graphSizing(graph)
	backCircle.attr("r", graph.rOrbit - graph.rSatellit)
	
	graph.txtSatellit
    	.attr("x", graph.rOrbit + graph.offset)
    	.attr("y", 0)
    	.attr("dy", ".35em")
		.attr("fill", function(d) {return d[5] === 1 ? "hsl(" + graph.hueMentor + ", 50%, 50%) " : 
			"hsl(" + graph.hueColl + ", 50%, 50%) "
				})
    	.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })
    	.style("text-anchor", function(d) { return d[2] < 270 && d[2] > 90 ? "end" : null; })
    	.attr("transform", function(d) { return d[2] < 270 && d[2] > 90 ? "rotate(180 " + (graph.rOrbit + graph.offset) + ",0)" : null; })
    		// give the length of the text string in pixel
    	.on("click", function(d) {  console.log("word width: " +this.getBBox().width+ "index:"+d[3])  ; });

	var middleArrow = rRoot+(graph.rOrbit-graph.rSatellit-rRoot)/2,
		middleShortLineA = (middleArrow + rRoot+12)/2,
		middleShortLineB = (middleArrow + graph.rOrbit-graph.rSatellit-10)/2;

//	circles representing the collaborators
	graph.ga.append("circle")
		.attr("cx", graph.rOrbit )
		.attr("cy", 0 )
		.attr("r", graph.rSatellit)
//		.attr("fill", function() { return "hsl(" + Math.random()*360 + ", 50%, 50%) " })
// 		.attr("fill", function(d) {
// 			return "rgb(200, 0," + colorScale(d[2]) + ")"
// 			})
		.attr("fill", function(d) {
			return d[5] === 1 ? "hsl(" + graph.hueMentor + ", 50%," + graph.saturationValueMentor(d[7]) + "%)" : 
				"hsl(" + graph.hueColl + ", 50%, " + graph.saturationValueColl(d[7]+d[6]) + "%)"
			})
		.attr("stroke", function(d) {return d[5] === 1 ? "hsl(" + graph.hueMentor + ", 50%, 50%) " : 
			"hsl(" + graph.hueColl + ", 50%, 50%) "
				})
		.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })
		.on("mouseover", function(d) { d3.select(this).attr("fill", "magenta")
		.attr("fill-opacity", 1.0) ; })
// 		.attr("r", 15); })
		.on("mouseout", function(d) { d3.select(this).attr("fill",function(d) {
			return d[5] === 1 ? "hsl(" + graph.hueMentor + ", 50%," + graph.saturationValueMentor(d[7]) + "%)" : 
				"hsl(" + graph.hueColl + ", 50%, " + graph.saturationValueColl(d[7]+d[6]) + "%)"
			})
		.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })
		.attr("r", graph.rSatellit); })
		.on("click", function(d) { 
			userClickCallback(graph.nameAU[d[3]]);
			// var ele = document.getElementById("pubTitle");
   //    		ele.innerHTML = "Publications with " + graph.nameAU[d[3]];
			if (graph.listPubPerAU != '') {
				printPubList(graph, graph.listPubPerAU[d[3]])
			}
			graph.loopSteps = d[3]-graph.previousIdx
			graph.previousIdx = d[3]
			console.log("graph.loopSteps "+graph.loopSteps)
			console.log("next graph.previousIdx "+graph.previousIdx)
			graph.circleOpacity = graph.listOpacity[d[3]]
// 			graph.opacityCopy = graph.circleOpacity.slice(0, graph.circleOpacity.length)
			rotateTheWheel(graph, graph.loopSteps, middleShortLineA, middleShortLineB)
			changeOpacity(graph)
            var ele = document.getElementById("pub_list_title");
            var number = graph.listPubPerAU[d[3]].length.toString()
            //number.toString()
            ele.innerHTML = "All "+number+" Publications of  <b>"+ graph.globalInfo.rootName+"</b> with <font color='Brown'>"+graph.nameAU[d[3]]+"</font>";
		});

					
	graph.ga.append("line")
	  .each( function(d,i) { 
		if (d[5] === 1 ) {
			d3.select(this)
			.attr("class", "link arrow")
    		.attr("marker-start", "url(#arrow2)")
			.attr("x1", rRoot+12)
			.attr("y1", 0)
 			.attr("x2", graph.rOrbit-graph.rSatellit)
			.attr("y2", 0)
			.attr("stroke-width", graph.stroleLine)
			.attr("stroke", "orange")
    	} else {
			d3.select(this)
    		.attr("marker-start", "url(#arrow)")
			.attr("x1", rRoot+12)
			.attr("y1", 0)
 			.attr("x2", rRoot+(graph.rOrbit-graph.rSatellit-rRoot)/2)
			.attr("y2", 0)
			.attr("stroke-width", graph.stroleLine)
			.attr("stroke", "red");
		}
    })
	.attr("opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] });
					
	graph.ga.append("line")
	  .each( function(d,i) { 
		if ( d[5] === 0) {
			d3.select(this)
    		.attr("marker-end", "url(#arrow3)")
			.attr("x1", rRoot+(graph.rOrbit-graph.rSatellit-rRoot)/2)
			.attr("y1", 0)
 			.attr("x2", graph.rOrbit-graph.rSatellit-10)
			.attr("y2", 0)
			.attr("stroke-width", graph.stroleLine)
			.attr("stroke", graph.colorRoot) 
    	}
    })
	.attr("opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] });

	// add the circle for the Label (collaboration strenght)
	graph.ga.append("circle")
	  .each( function(d,i) { 
		if (d[5] === 1 ) {
			d3.select(this)
			.attr("cx", middleShortLineB )
			.attr("cy", 0 )
			.attr("r", graph.rLabel)
			.attr("fill", "white" )
			.attr("fill-opacity", 1)
    	} else {
			d3.select(this)
			.attr("cx", middleShortLineA )
			.attr("cy", 0 )
			.attr("r", graph.rLabel)
			.attr("fill", "white" )
			.attr("fill-opacity", 1)						
		}
    })
    .attr("opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] });

	graph.ga.append("circle")
	  .each( function(d,i) { 
		if ( d[5] === 0) {
			d3.select(this)
			.attr("cx", middleShortLineB )
			.attr("cy", 0 )
			.attr("r", graph.rLabel)
			.attr("fill", "white" )
			.attr("fill-opacity", 1)
		}
	})
    .attr("opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] });

	// add the text Label (collaboration strenght)
	graph.txtLabel = graph.graphRoot.selectAll("g.author");	
	
	graph.txtLabel.append("text")
	  	.each( function(d,i) { 
		if (d[5] === 1 ) {
			d3.select(this)
    		.text(function(d) { return d[7] })
    		.attr("id", "labelText1")
			.attr("font-family", "sans-serif")
			.attr("font-size", "12px")
    		.attr("x", middleShortLineB )
    		.attr("y", 0)
    		.attr("dx", function(d) { return d[7] > 9 ? "-.60em" : "-.30em"})
    		.attr("dy", ".35em")
			.attr("fill", "orange")    			    			
    		.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })
     		.style("text-anchor", function(d) { "middle" })
//     		.style("dominant-baseline", function(d) { "middle" })
     		.attr("transform", function(d) { return "rotate(" + d[2] + "," + middleShortLineB +",0)" });
    	} else {
			d3.select(this)
    		.text(function(d) { return d[6] })
    		.attr("id", "labelText2")
			.attr("font-family", "sans-serif")
			.attr("font-size", "12px")
    		.attr("x", middleShortLineA )
    		.attr("y", 0)
    		.attr("dx", function(d) { return d[6] > 9 ? "-.60em" : "-.30em"})
    		.attr("dy", ".35em")
			.attr("fill", "red")    			    			
    		.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })
     		.style("text-anchor", function(d) { "middle" })
     		.attr("transform", function(d) { return "rotate(" + d[2] + "," + middleShortLineA +",0)" });
		}
    })
    .attr("opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] });

	graph.txtLabel.append("text")
	  	.each( function(d,i) { 
		if (d[5] === 0 ) {
			d3.select(this)
    		.text(function(d) { return d[7] })
    		.attr("id", "labelText1")
			.attr("font-family", "sans-serif")
			.attr("font-size", "12px")
    		.attr("x", middleShortLineB )
    		.attr("y", 0)
    		.attr("dx", function(d) { return d[7] > 9 ? "-.60em" : "-.30em"})
    		.attr("dy", ".35em")
			.attr("fill", graph.colorRoot)    			    			
    		.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })
     		.style("text-anchor", function(d) { "middle" })
//     		.style("dominant-baseline", function(d) { "middle" })
     		.attr("transform", function(d) { return "rotate(" + d[2] + "," + middleShortLineB +",0)" });
		}
	})
    .attr("opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] });
}
//********** END GRAPH DISPLAY ************************************

	function changeOpacity(graph) {
	
		graph.ga.selectAll("circle")
		.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })	
		
		graph.ga.selectAll("line")
		.attr("opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })	
		
		if (graph.loopSteps === 0){
		
		if (graph.previousIdx === 0) {
			graph.txtLabel.selectAll("text")
			.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })	
			}

            var tempTxt1 = graph.graphRoot.selectAll(".a.axis")
				.selectAll("g.author")
				.select("#labelText1");

			tempTxt1
			.transition()
			.duration(0)    			    			
            .each("end", function(d) { 
				tempTxt1
     			.attr("fill-opacity", function(d,i) { return graph.circleOpacity[i] });
            });
            var tempTxt2 = graph.graphRoot.selectAll(".a.axis")
				.selectAll("g.author")
				.select("#labelText2");

			tempTxt2
			.transition()
			.duration(0)    			    			
            .each("end", function(d) { 
				tempTxt2
     			.attr("fill-opacity", function(d,i) { return graph.circleOpacity[i] });     			
            });
			}
				
	}
	
	
	function resetOpacity(graph) {
	
		graph.ga.selectAll("circle")
		.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })	
		
		graph.ga.selectAll("line")
		.attr("opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[d[3]]] })	
		
		graph.txtLabel.selectAll("text")
			.attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[i]] })	
				
	}
	
	
	function printPubList(graph, listID)
	{
//   		var listID = graph.listPubPerAU[authorKey]
  		var textTI = [];

  		for (var i = 0; i < listID.length; i++) { 
    		textTI.push(graph.titleList[listID[i]]);
		}	

		var selectDIV = d3.select("#listPubDiv");
		selectDIV.select("ul").selectAll("li").remove();
  		selectDIV.select("ul")
  			 .selectAll("li")
             .data(textTI)
             .enter()
             .append("li")
             .text(function(d){return d;});
  	}
  
 function rotateTheWheel(graph, wheelStep, middleShortLineA, middleShortLineB) {
// 			circShiftOpacity(!graph.dataPop)
	if (wheelStep > 0) {
		graph.dataPop = true
	} else {
		graph.dataPop = false
		wheelStep = Math.abs(wheelStep)
	}
					
	for (var ib = 0; ib < wheelStep; ib++) { 
		circShift(graph, graph.dataPop)
		graph.graphRoot.selectAll(".author").data(graph.dataset)
		.transition()
		.duration(function(d) {return wheelStep > graph.nbSatellit/2 ? graph.timerScale(graph.nbSatellit - wheelStep) : graph.timerScale(wheelStep) } )    			    			
		.attr("transform", function(d) { return "rotate(" + -d[2] + ")"; })
		console.log("duration: " + wheelStep )
									
		graph.txtAuthors = graph.graphRoot.selectAll(".a.axis")
			.selectAll("g.author")
			.select("text");
					
		graph.txtAuthors
// 			.attr("fill", function(d) {return d[5] === 1 ? "hsl(" + graph.hueMentor + ", 50%, 50%) " : 
// 					"hsl(" + graph.hueColl + ", 50%, 50%) "
// 				})
		.transition()
		.duration(500)    			    			
        .each("end", function(d) { 
			graph.txtAuthors
			.attr("font-weight", function(d) { return d[2] == 0 ? "bold" : "normal"})
			.attr("font-size", function(d) { return d[2] == 0 ? "16" : "12"})
            .attr("fill-opacity", function(d,i) { return graph.opacityValue[graph.circleOpacity[i]] })
            .style("text-anchor", function(d) { return d[2] < 270 && d[2] > 90 ? "end" : null; })
	    	.attr("transform", function(d) { return d[2] < 270 && d[2] > 90 ? "rotate(180 " + (graph.rOrbit + graph.offset) + ",0)" : null; })
        });
        
        var tempTxt1 = graph.graphRoot.selectAll(".a.axis")
			.selectAll("g.author")
			.select("#labelText1");

		tempTxt1
		.transition()
		.duration(0)    			    			
        .each("end", function(d) { 
			tempTxt1
 			.attr("transform", function(d) { return "rotate(" + d[2] + "," + middleShortLineB +",0)" })
 			.attr("fill-opacity", function(d,i) { return graph.circleOpacity[i] });
        });

        var tempTxt2 = graph.graphRoot.selectAll(".a.axis")
			.selectAll("g.author")
			.select("#labelText2");

		tempTxt2
		.transition()
		.duration(0)    			    			
        .each("end", function(d) { 
			tempTxt2
 			.attr("transform", function(d) { return "rotate(" + d[2] + "," + middleShortLineA +",0)" })
 			.attr("fill-opacity", function(d,i) { return graph.circleOpacity[i] });     			
        });	
    }
};

 	//circular shift (left-Right or oposite) of data in graph.dataset (to rotate the wheel !)
	function circShift(graph, n) {
		if (n === true) {
			graph.dataset.unshift(graph.dataset.pop());
		} else {
			graph.dataset.push(graph.dataset.shift());
		}
	}

	// function circShiftOpacity(graph, n) {
	// 	if (n === true) {
	// 		graph.opacityCopy.unshift(graph.opacityCopy.pop());
	// 	} else {
	// 		graph.opacityCopy.push(graph.opacityCopy.shift());
	// 	}
	// }
			
	function graphSizing(graph) {
		graph.rOrbit = graph.height / 2 - graph.maxTxtWidth - graph.rSatellit;

		if (Math.PI * 2 * graph.rOrbit / graph.nbSatellit < 2 * graph.rSatellit) {
			console.log("Overlap... increase DIV Size !!");
		}

		console.log(Math.PI * 2 * graph.rOrbit / graph.nbSatellit);
	}

	function initDataset(graph, jsondata) {
//		graph.graphRoot.selectAll("*").remove();
		graph.previousIdx = 0,
		graph.titleList = jsondata["titleList"];
		graph.listPubPerAU = jsondata["listPubPerAU"];
		graph.globalInfo = jsondata["globalInfo"];
		graph.dataset = jsondata["dataStruct"];
		graph.listOpacity = jsondata["opacity"];
		graph.circleOpacity = d3.range(graph.dataset.length).map(function() {return 1.0});
		graph.nameAU = jsondata["nameAU"];
		graph.textArrayRoot = graph.globalInfo.rootName.split(" ");	
		console.log(graph.textArrayRoot)
		graph.nbSatellit = graph.dataset.length
		graph.saturationValueColl = d3.scale.linear()
							.domain([1,graph.globalInfo.maxCollStrength])
							.rangeRound([90,50])
		graph.saturationValueMentor = d3.scale.linear()
							.domain([1,graph.globalInfo.maxMentorStrength])
							.rangeRound([90,50])
        all_pub = d3.range(graph.titleList.length)
        graph.number_pub = graph.titleList.length.toString()
        //all_pub.shift()
        printPubList(graph, all_pub)
        var ele = document.getElementById("pub_list_title");
            ele.innerHTML = "All "+graph.number_pub+" Publications of  <b>"+ graph.globalInfo.rootName+"</b>";

//		displayStarGraph()
	}

$.fn.extend({
	'starGraph': starGraph
});