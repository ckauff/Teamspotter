from __future__ import division
from Bio import Entrez
from Bio import Medline
from difflib import SequenceMatcher
import createColorGradient
from collections import defaultdict
import networkx as nx
import numpy as np
import xfrange as xfrange
import math
import re


def myPubMedQuery(authorName):
    Entrez.email = "claude.kauffmann@gmail.com"
    handle = Entrez.esearch(db="pubmed", term=authorName, retmax=99999999)
    record = Entrez.read(handle)
    # print record
    print "=============="
    idlist = record["IdList"]
    print idlist
    print len(idlist)
    exp = re.compile('^([^[]*[^ ]+)[ ]*\[.*')
    teamLeader = exp.match(record["QueryTranslation"]).groups()[0]
    print "Team Leader: " + teamLeader

    # Query the record from idlist
    # handle = Entrez.efetch(
    #     db="pubmed", id=idlist, rettype="medline", retmode="text")
    # print handle
    # records = Medline.parse(handle)
    # records = list(records)
    # print records[0]
    # print "++++++++++++++++++++++++++++++++++++"
    # print "len Records: ", len(records)
    # print "++++++++++++++++++++++++++++++++++++"
    # return {'records': records, 'idlist': idlist}
    return {'idlist': idlist}
#    jsonAU = computeTeamLeaderGraph(records)
#    return jsonAU;

def parseFromMedlineFile(filename):
    input = open(filename)
    records = Medline.parse(input)
    records = list(records)
    print records[0]
    print "++++++++++++++++++++++++++++++++++++"
    print "len Records: ", len(records)
    print "++++++++++++++++++++++++++++++++++++"
    return records


def teamSpotter(records):
    foo = {}    # All authors dictionary and count occurrence in article
# linkAllAU = defaultdict(set) # dictionary of all authors, Key = AU,
# value = FAU
# import myPubMedQueryForD3js as pm
# rec = pm.parseFromMedlineFile("/Users/ckc/Downloads/AAA_2017.txt")
    linkAllAU = {}

    for record in records:
        FAUs = record.get("FAU", "?")
        FAUs = [k.title().translate(None, ",") for k in FAUs]
        for FAU in FAUs:
            foo[FAU] = foo.get(FAU, 0) + 1
#        for  i in range(0,len(FAU)):
#           foo[FAU[i]] = foo.get(FAU[i],0) + 1

    print foo
    allAU = dict(zip(foo.keys(), range(0, len(foo.keys()))))
    allAUinv = {y: x for x, y in allAU.iteritems()}
    print allAUinv
    for record in records:
        authors = [k.title().translate(None, ",") for k in record.get("FAU", "?")]
        # remove last author from list
        last_author = authors.pop()
#       construct the connectivity matrix
        for author_name in authors:
            linkAllAU[
                (allAU[last_author], allAU[author_name])
            ] = linkAllAU.get((allAU[last_author], allAU[author_name]), 0) + 1

    #   construct the weighted connectivity for graph connected graph extraction
    wlinkAllAU = [(a[0], a[1], b) for a, b in linkAllAU.items()]
    G = nx.Graph()
    G.add_weighted_edges_from(wlinkAllAU)
#    G.add_edges_from(linkAllAU.keys())
    connG = sorted(nx.connected_components(G), key = len, reverse=True)
    subG = nx.connected_component_subgraphs(G)
    print "***Nb CC: ", nx.number_connected_components(G)

    for teams in connG:
        firstTeam = {allAUinv[i]: foo[allAUinv[i]] for i in teams}
        firstTeam = sorted(firstTeam.items(), key=lambda x: x[1], reverse=True)
        print "team leader:", firstTeam[0], "(", len(firstTeam), ")"
#       print firstTeam
        print "------------------------------"

    firstTeam = {allAUinv[i]: foo[allAUinv[i]] for i in connG[0]}
    firstTeam = sorted(firstTeam.items(), key=lambda x: x[1], reverse=True)
    print "nb Teams: ", len(connG)
    print max(linkAllAU.values())
    return {"firstTeam":firstTeam, "subG":subG}


def computeTeamLeaderGraph(records):

    foo = {}    # All authors dictionary and count occurrence in article
    # dictionary of all authors, Key = AU, value = FAU
    dictAllAU = defaultdict(list)
    # Last Authors (last place on the Author list of a publication)
    fooLast = {}
    # First Authors (first place on the Author list of a publication)
    fooFirst = {}
    fooLink = {}
    # betwen Authors (between first and last place on the Author list of a
    # publication)
    fooother = {}
    yearLeader = {}
    yearOther = {}
    yearFirst = {}
#   create an empty Title list of publication
    titleList = [None] * len(records)
    AUinRecords = [None] * len(records)
    mentorAU = {}     # Author who is Last Author when the teamLeader is First
    lenRecords = len(records)
#   to change key/value order in a dictionary
#    dictAllFAU = {y:x for x,y in dictAllAU.iteritems()}

    rIter = 0
    for record in records:
        #       print record.get("DP", "?")
        #       print record.get("AD", "?")
        #       print (record.get("AD", "?")[-1]).title()
        AUinRecords[rIter] = record.get("AU", "?")
        PMID = record.get("PMID", "?")
        datePub = record.get("DP", "?")[:4]
        titleList[rIter] = datePub + " : " + record.get("TI", "?")
        FAU = record.get("FAU", "?")
        FAU = [k.title().translate(None, ",") for k in FAU]
        fooLast[(FAU[-1])] = fooLast.get((FAU[-1]), 0) + 1
        fooFirst[(FAU[0])] = fooFirst.get((FAU[0]), 0) + 1
        for i in range(0, len(FAU)):
            foo[FAU[i]] = foo.get(FAU[i], 0) + 1
            dictAllAU[FAU[i]].append(rIter)
        rIter += 1
#    print zip(titleList, AUinRecords)
#    return dictAllAU

# def restToDo():

#    print '****foo*******'
#    print foo
#    print '****foo LAST*******'
#    print fooLast
    print '****dictAllAU*******'
    print dictAllAU

    nameWithDate = dict([(i, []) for i in fooLast.keys()])
#    print '*****nameWithDate******'
#    print nameWithDate

    # print "Last Author %s" % (record.get("AU", "?")[-1])

    print '***********'
    teamLeaderAU = sorted(foo, key=foo.get, reverse=True)[0]

    print "TeamLeader: " + teamLeaderAU + "(" + str(foo[teamLeaderAU]) + "/" + str(len(records)) + ")"
#     if teamLeaderAU in fooFirst:
#       print "First A : " + str(fooFirst[teamLeaderAU])
#       print "Middle A: " + str(foo[teamLeaderAU] - (fooFirst[teamLeaderAU]+fooLast[teamLeaderAU]))
#         print " Last A: " + str(fooLast[teamLeaderAU])

    if len(records) != foo[teamLeaderAU]:
        print "=====PROBLEM IN LEADER NAME=============", len(records) - foo[teamLeaderAU]
        listFoo = list(foo)
        for inListAU in listFoo:
            m = SequenceMatcher(None, teamLeaderAU, inListAU)
            if m.ratio() > 0.8:
                print teamLeaderAU, " ", m.ratio(),  " and ", inListAU, "(", foo[inListAU], ") : ", " Full Name: ", dictAllAU[inListAU]
    print '=============================================='

    for record in records:
        datePub = record.get("DP", "0")[:4]
        print datePub
        FAU = record.get("FAU", "?")
        FAU = [k.title().translate(None, ",") for k in FAU]
        if FAU[-1] in teamLeaderAU:
            nameWithDate[teamLeaderAU].append(int(datePub))
            yearLeader[datePub] = yearLeader.get(datePub, 0) + 1
        elif FAU[0] in teamLeaderAU:
            yearFirst[datePub] = yearFirst.get(datePub, 0) + 1
#           print "yearFirst : ", yearFirst[datePub]
            mentorAU[FAU[-1]] = mentorAU.get(FAU[-1], 0) + 1
        else:
            yearOther[datePub] = yearOther.get(datePub, 0) + 1
#        print "authors:", FAU[-1] + ' ' + datePub
        nameWithDate[FAU[-1]].append(int(datePub))
        for i in range(len(FAU) - 1):
            # nameWithDate[FAU[i]].append(int(datePub))
            fooother[FAU[i]] = fooother.get(FAU[i], 0) + 1
            if FAU[i] in fooLast:
                if teamLeaderAU in fooLast:
                    bb = FAU[-1] + ',' + FAU[i]
                else:
                    bb = FAU[i] + ',' + teamLeaderAU
                    print "-=-=-=-=-=-=-=-=", bb
                fooLink[bb] = fooLink.get(bb, 0) + 1
                nameWithDate[FAU[i]].append(int(datePub))
 

#    print '*****nameWithDate full******'
#    print nameWithDate
#    print '*****yearFirst******'
#    print "yearFirst : ", yearFirst
#    print "yearLeader : ", yearLeader
#    print "yearOther : ", yearOther
                # search for the min and max publication dates
    flagDate = True
    minDate = 999999
    maxDate = 0
    if any(yearLeader):
        minDate = min(yearLeader)
        maxDate = max(yearLeader)
    if any(yearOther):
        minDate = min(minDate, min(yearOther))
        maxDate = max(maxDate, max(yearOther))
    if any(yearFirst):
        minDate = min(minDate, min(yearFirst))
        maxDate = max(maxDate, max(yearFirst))
    else:
        flagDate = False
#    if flagDate:
#        print 'minDate : ' + str(minDate) + 'maxDate : ' + str(maxDate)


        # create a continuous date list between minDate and maxDate+1
    listDate = [str(x) for x in range(int(minDate), int(maxDate) + 1)]

    dateArray = [
        ['Year', 'as Senior Author', 'as First Author', 'as Collaborator']]
    yLeader = 0
    yFirst = 0
    yCol = 0
    for x in listDate:
        if yearLeader.has_key(x):
            yLeader = yearLeader[x]
        else:
            yLeader = 0
        if yearFirst.has_key(x):
            yFirst = yearFirst[x]
        else:
            yFirst = 0
        if yearOther.has_key(x):
            yCol = yearOther[x]
        else:
            yCol = 0
        dateArray.append([x, yLeader, yFirst, yCol])

        #yearLeaderSorted=sorted(yearLeader.iteritems(), key=operator.itemgetter(0))
        #yearOtherSorted=sorted(yearOther.iteritems(), key=operator.itemgetter(0))

#    print dateArray
#    print '******dateArray*****'

    print '****fooLink*******'
    print fooLink
    #   print sum(fooLast.values())
#    print len(fooLink)

#    print '*****fooother******'

    #   fooother = set(foo.keys()) - set(fooLast.keys())
    #    fooother = [ k for k in foo if k not in fooLast ]
    #    print fooother

#    print '***********'

    diff = [k for k in fooFirst if k not in fooLast]
    print diff

    print '*****mentor******'

    mentor = [k for k in fooLast if k not in fooother]
#    print mentor
    print "Mentor AU: ", [k for k in mentorAU if k not in fooother]

#    print '****collaborators*******'
#    collaborators = [ k for k in fooLast if k not in mentor ]
#    print collaborators

#    print '****fooFirst*******'
#    print fooFirst

    nodeContent = []
    #    nodesAU['key'] = teamLeaderAU
    #    nodesAU['color'] = "lightblue"

# List creation with a numeric Key
#sumAU = list(mentorAU) + collaborators
 #   sumAU = mentor + collaborators

    directLink = {k: l for k, l in fooLink.iteritems() if teamLeaderAU in k}
    allOtherLink = list(set(fooLink) - set(directLink))
    print '*****directLink******'
    print directLink
#    print '*****allOtherLink******'
#    print allOtherLink

#   Compute Collaboration Strength for all Authors
    allAU = dict()
    for k, l in directLink.iteritems():
        splitAU = k.split(",")
        allAU[splitAU[0]] = allAU.get(splitAU[0], 0) + l
        allAU[splitAU[1]] = allAU.get(splitAU[1], 0) + l

    allUniqueAU = list(allAU)

#    for k in allUniqueAU:
#       print k

    leaderIdx = allUniqueAU.index(teamLeaderAU)
    if leaderIdx != 0:
        allUniqueAU[0], allUniqueAU[leaderIdx] = allUniqueAU[
            leaderIdx], allUniqueAU[0]

        # unique ID for each Author, the Leader ID == 0
    allToLeader = dict(zip(allUniqueAU, range(len(allUniqueAU))))

    # list of publication for each Author
    listPubPerAU = [dictAllAU[auRef] for auRef in allUniqueAU]
#    print listPubPerAU
#     print "******DEBUG print*******"
#     print len(listPubPerAU)
#     print listPubPerAU
#     print len(allUniqueAU)

    # correspondance Table (np.array) between authors and publication
    # if large array, use sparse
    authorsPubArray = np.zeros((lenRecords, len(allUniqueAU)), dtype=bool)
    for (id, pubID) in enumerate(listPubPerAU):
        authorsPubArray[pubID, id] = True

# compute the list opacity to show links between Author listed on the same
# paper
    listOpacity = []
    initFalse = [False] * len(allUniqueAU)
    varLogicOr = initFalse
    for i in range(len(allUniqueAU)):
        selForAU = authorsPubArray[:, i]
#       print selForAU
        for j, item in enumerate(selForAU):
            if item == True:
                #                   print j
                #                   print varLogicOr
                #                   print list(authorsPubArray[j,:])
                varLogicOr = list(
                    np.logical_or(varLogicOr, list(authorsPubArray[j, :])))
        listOpacity.append([int(k) for k in varLogicOr][1:])
        varLogicOr = initFalse

    print "*****listOpacity*******"
    print listOpacity

# end list creation

#    print '*****nodesAU******'
    # print nodeContent

    linkMentor = []
    linkColl = []
    simpleLink = list(directLink)

    wslc = 0
    wdlc = 0
    for k in directLink:
        splitAU = k.split(',')
        if splitAU[1] + ',' + splitAU[0] in simpleLink:
            del simpleLink[
                simpleLink.index(k.split(',')[1] + ',' + k.split(',')[0])]
            if splitAU[1] == teamLeaderAU:
                wdlc = max(allAU[splitAU[0]], wdlc)
            else:
                wdlc = max(allAU[splitAU[1]], wdlc)
        else:
            if splitAU[1] == teamLeaderAU:
                wslc = max(allAU[splitAU[0]], wslc)
            else:
                wslc = max(allAU[splitAU[1]], wslc)

    print "***** wslc ***** wdlc ***"
    print wslc, wdlc
    doubleLink = list(set(directLink) - set(simpleLink))

#    print '*****simpleLink******'
#    print simpleLink

    mentor = []
    for k in simpleLink:
        mentor.append(k.split(',')[0])
        mentor.append(k.split(',')[1])

    mentor = list(set(mentor))

    colorGradSimple = createColorGradient.linear_gradient(
        "#CBFFD0", "#22FF37", wslc)
    colorHexSimple = colorGradSimple["hex"]
    print colorHexSimple
    colorGradDouble = createColorGradient.linear_gradient(
        "#FFB5AF", "#FF2921", wdlc)
    colorHexDouble = colorGradDouble["hex"]
    print colorHexDouble
    print '*******', len(colorHexDouble)
    for k in allUniqueAU:
        if k != teamLeaderAU and k in mentor:
            print allAU[k], colorHexSimple[allAU[k] - 1]

    print '****allUniqueAU***'
#    print allUniqueAU
    print '*******'

    for k in allUniqueAU:
        if k != teamLeaderAU and k in mentor:
            nodesAU = {
                'key': allToLeader[k],
                'text': k,
                'color': colorHexSimple[allAU[k] - 1],
            }
        else:
            if k != teamLeaderAU:
                nodesAU = {
                    'key': allToLeader[k],
                    'text': k,
                    'color': colorHexDouble[allAU[k] - 1],
                }
            else:
                nodesAU = {
                    'key': allToLeader[k],
                    'text': k,
                    'color': "lightblue",
                }
        nodeContent.append(nodesAU)

    print '*****doubleLink******'
    print doubleLink
    print '--------------------'
    print '*****simpleLink******'
    print simpleLink
    print '--------------------'

    wsl = []
    for k in simpleLink:
        wsl.append(fooLink[k])
        linkAU = {
            'from': allToLeader[k.split(',')[0]],
            'textTO': 0,
            'textFROM': fooLink[k],
            "isMentor": 1
        }
        linkMentor.append(linkAU)

    idxwsl = sorted(range(len(wsl)), key=lambda k: wsl[k], reverse=False)
    linkMentor = [linkMentor[k] for k in idxwsl]

    #   find collaborator with double link
    wdl = []
    while doubleLink:
        kfrom = doubleLink[0]
        kto = kfrom.split(',')[1] + ',' + kfrom.split(',')[0]
        #   strength of the link between Leader and collaborator
        wdl.append(fooLink[kto] + fooLink[kfrom])
        if kfrom.split(',')[0] == teamLeaderAU:
            linkAU = {
                'from': allToLeader[kfrom.split(',')[1]],
                'textTO': fooLink[kto],
                'textFROM': fooLink[kfrom],
                "isMentor": 0
            }
        else:
            linkAU = {
                'from': allToLeader[kfrom.split(',')[0]],
                'textTO': fooLink[kfrom],
                'textFROM': fooLink[kto],
                "isMentor": 0
            }
        del doubleLink[0]
        del doubleLink[doubleLink.index(kto)]
        linkColl.append(linkAU)

    print '*****wdl******'
    print wdl
    idxwdl = sorted(range(len(wdl)), key=lambda k: wdl[k], reverse=True)
    print idxwdl
    linkColl = [linkColl[k] for k in idxwdl]

#   merge the two lists
#     linkContent = linkColl + linkMentor[::-1]
    linkContent = linkColl + linkMentor
    print "*******linkContent*******"
    print linkContent
    print len(linkContent)

    angleDEG = xfrange.xfrange(0, 360, 360 / len(linkContent))

    # fill the data structure for my D3js application
    dataStruct = []
    keySort = [0] * len(linkContent)
    for i in range(len(linkContent)):
        cosAng = math.cos(math.radians(angleDEG[i]))
        sinAng = math.sin(math.radians(angleDEG[i]))
        keySort[i] = linkContent[i]['from'] - 1
#       linkContent[i]['from']-1 because the rootAU is removed from the list
        cont1 = [cosAng, sinAng, angleDEG[i], i, linkContent[
            i]['from'] - 1, linkContent[i]['isMentor']]
        cont1 = cont1 + [linkContent[i]['textTO'], linkContent[i]['textFROM']]
        dataStruct.append(cont1)

# reorder the Author name list (and exclude the leader at the [0] place)
    nameAU = allUniqueAU[1:]
    nameAU = [nameAU[i] for i in keySort]

# reorder the Row and Column opacity list (and exclude the leader at the
# [0] place)
    opacityAU = listOpacity[1:]
    opacityAU = [opacityAU[i] for i in keySort]

    # reorder the publication List for each Author
    listPubPerAU = listPubPerAU[1:]
    listPubPerAU = [listPubPerAU[i] for i in keySort]
    print "********listPubPerAU*********"
    print len(listPubPerAU)
    print len(keySort)
    print keySort
    print opacityAU

    for i in range(len(keySort)):
        opacityAU[i] = [opacityAU[i][j] for j in keySort]

        if not wsl:
            wsl = [1, 0]

        if not wdl:
            wdl = [1, 0]

    globalInfo = {'rootName': allUniqueAU[
        0], 'maxMentorStrength': max(wsl), 'maxCollStrength': max(wdl)}
    print "*******dataStruct*******"
    print dataStruct
    print "**************"

#     nameAndDate = []
#     for k, v in nameWithDate.iteritems():
#         if v:
#             nameAndDate.append([k, min(v)-1, max(v)])
#
#     if teamLeaderAU in fooFirst:
#       pieChartTeamLeader = [ ['Published as', 'Number'], ['Senior Aut.', fooLast[teamLeaderAU]],
#       ['First Aut.', fooFirst[teamLeaderAU]],['Collaborator', foo[teamLeaderAU] - (fooFirst[teamLeaderAU]+fooLast[teamLeaderAU])]]
#     else:
#       pieChartTeamLeader = [ ['Published as', 'Number'], ['Senior Aut.', fooLast[teamLeaderAU]],
#       ['First Aut.', 0,['Collaborator', foo[teamLeaderAU] - fooLast[teamLeaderAU]]] ]
#

    # Format JSON output for all variable
#    jsonAU =  {"nodes": nodeContent, "links": linkContent, "yearLeader": yearLeaderSorted, "yearOther": yearOtherSorted}
#     jsonAU =  {"nodes": nodeContent, "links": linkContent, "dateArray": dateArray, \
#       "nameAndDate": nameAndDate, "pieChartTeamLeader": pieChartTeamLeader, "titleList": titleList, "listPubPerAU": listPubPerAU}

#   the rootAU is removed from the list
    jsonAU = {"globalInfo": globalInfo, "dataStruct": dataStruct, "opacity": opacityAU, "nameAU": nameAU,
              "titleList": titleList, "listPubPerAU": listPubPerAU}

    print jsonAU

    # testList = []
#     for k in fooLink:
#       splitk = k.split(',')
#       vark = {
#           'source': splitk[0],
#           'target': splitk[1],
#           'type': "suit"
#           }
#         testList.append(vark)

#     with open('jsonAU.txt', 'w') as outfile:
#        json.dump(testList, outfile)

    return jsonAU
