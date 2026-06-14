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
import pandas as pd
import json
import glob
import itertools
import unicodedata
import os


def my_pubmed_esearch(authorName):
    Entrez.email = "claude.kauffmann@gmail.com"
    handle = Entrez.esearch(db="pubmed", term=authorName+"[Full Author Name]", retmax=99999999)
    record = Entrez.read(handle)
    # print record
    print "=============="
    idlist = record["IdList"]
    print idlist
    print len(idlist)
    exp = re.compile('^([^[]*[^ ]+)[ ]*\[.*')
    teamLeader = exp.match(record["QueryTranslation"]).groups()[0]
    print "author: " + teamLeader
    return {"idlist": idlist, "author": teamLeader}
#    jsonAU = computeTeamLeaderGraph(records)
#    return jsonAU;


def my_pubmed_efetch(puid_list):
    # Query the record from idlist
    Entrez.email = "claude.kauffmann@gmail.com"
    handle = Entrez.efetch(
        db="pubmed", id=puid_list, rettype="medline", retmode="text")
    # print handle
    records = Medline.parse(handle)
    records = list(records)
    print records[0]
    print "++++++++++++++++++++++++++++++++++++"
    print "len Records: ", len(records)
    print "++++++++++++++++++++++++++++++++++++"
    rep_dict = {}
    for i in range(len(puid_list)):
        rep_dict[puid_list[i]] = records[i]
    return rep_dict


def write_json_file(var_to_write, filename):
    with open(filename, 'w') as outfile:
        json.dump(var_to_write, outfile, sort_keys=True, indent=4,
                ensure_ascii=False)


def read_json_file(filename):
    with open(filename, 'w') as infile:
        json.read(infile, "r")


def read_excel_crchum():
    filename = '/Users/ckc/Documents/liste_chercheurs_CRCHUM.xls'
    data = pd.read_excel(filename)
    return data


def check_author_list(crchum_reseach_axe):
    for Author in crchum_reseach_axe:
        if type(Author) is not float:
            Author = unicodedata.normalize('NFKD', Author).encode('ascii', 'ignore')
            print Author


def esearch_pubmed_chercheurs_crchum(crchum_reseach_axe):
    crchum_dict = {}
    # filename = '/Users/ckc/Documents/liste_chercheurs_CRCHUM.xls'
    # data = pd.read_excel(filename)
    for Author in crchum_reseach_axe:
        if type(Author) is not float:
            Author = unicodedata.normalize('NFKD', Author).encode('ascii', 'ignore')
            rep = my_pubmed_esearch(Author)
            if len(rep['idlist']):
                crchum_dict[rep["author"]] = rep['idlist']
    return crchum_dict


def batch_esearch_crchum():
    data = read_excel_crchum()
    axes_name = data.columns.values.tolist()
    for axe_name in axes_name:
        result = esearch_pubmed_chercheurs_crchum(list(data[axe_name]))
        write_json_file(result, "/Users/ckc/Documents/Projets/pubMed_toos/crchum_research_axe/" +
            "puid_" + axe_name + ".json")
        

def merge_all_uid_list():
    name_prefix = {}
    name_prefix['puid_NEUROSCIENCE'] = 'NEURO'
    name_prefix['puid_IMAGERIE_ET_INGENIERIE'] = 'IMA'
    name_prefix['puid_CARDIOMETABOLIQUE'] = 'CARDIO'
    name_prefix['puid_INSULTE_TISSULAIRE'] = 'INSU'
    name_prefix['puid_RISQUES_PREVENTION_ET_PROMOTION_DE_LA_SANTE'] = 'RISQUE'
    name_prefix['puid_EVALUATION_SYSTEMES_DE_SOINS_ET_SERVICES'] = 'SOINS'
    name_prefix['puid_CANCER'] = 'CANCER'
    json_list = glob.glob("/Users/ckc/Documents/Projets/pubMed_toos/crchum_research_axe/*.json")

    full_pid_list = []
    full_author_list = []
    full_author_dict = {}
    all_research_axes = {}
    for file_json in json_list:
        with open(file_json) as data_file:
            data = json.load(data_file)
            filename, file_extension = os.path.splitext(file_json)
            name_axe = os.path.basename(filename)
            print "======= Name Axe: " + name_axe + " Nb Researcher: " + str(len(data))
            all_research_axes[name_axe] = data
            data_list = list(itertools.chain.from_iterable(data.values()))
            author_list = data.keys()
        full_pid_list = full_pid_list + data_list
        full_author_list = full_author_list + author_list
        name_list = [name_prefix[name_axe] for i in range(len(full_author_list))]
        full_author_dict.update(dict(zip(author_list, name_list)))

    # eliminate doublon in the list
    full_pid_list = list(set(full_pid_list))
    full_author_list = list(set(full_author_list))
    out_dict = {"full_pid_list": full_pid_list, "full_author_list": full_author_list,
        "full_author_dict": full_author_dict}
    out_dict.update(all_research_axes)
    return out_dict


def test_author_connection(all_records):
    full_list = merge_all_uid_list()
    full_author_list = full_list["full_author_list"]
    full_author_dict = full_list["full_author_dict"]
    classes = []
    file_json = "/Users/ckc/Documents/Projets/pubMed_toos/crchum_research_axe/backup/name_axe_crchum.json"
    with open(file_json) as data_file:
        list_axe_crchum = json.load(data_file)
    # example with CANCER axe list
    for axes_name in list_axe_crchum:
        axe = full_list[axes_name]
        axe_researchers = axe.keys()
        # file_json = "/Users/ckc/Documents/Projets/pubMed_toos/crchum_research_axe/backup/all_records.json"
        # with open(file_json) as data_file:
        #     all_records = json.load(data_file)
        for researcher in axe_researchers:
            pmid_list = axe[researcher]
            researcher_conc = '_'.join(researcher.replace(',', '').split())
            foo = {}
            for pmid in pmid_list:
                authors_FAU = all_records[pmid]["FAU"]
                for author in authors_FAU:
                    if author not in researcher and author in full_author_list:
                        foo[author] = foo.get(author, 0) + 1

            print researcher, " IS CRCHUM: ", foo.keys()
            print "--------------------"
            import_list = []
            for name in foo.keys():
                name_conc = '_'.join(name.replace(',', '').split())
                import_list.append('CRCHUM.' + full_author_dict[name] + '.'+name_conc)

            # if import_list:
            classes.append({'name': 'CRCHUM.' + full_author_dict[researcher] + '.'+researcher_conc,
                    'size':200,"imports":import_list}) 
    return classes


def analyze_crchum_axe_results(classes_conn):
    all_names = []
    links_axes = {}
    for author in classes_conn:
        author_info = (author["name"]).split('.')
        all_names.append(author_info[2])
        link_source = author_info[1]
        for linked_aut in author["imports"]:
            link_info = linked_aut.split('.')
            link_target = link_info[1]
            link_name = link_source+'-'+link_target
            links_axes[link_name] = links_axes.get(link_name, 0) + 1
            all_names.append(link_info[2])
    return links_axes


def format_data_for_sankey_diagram(links_axes):
    sankey = []
    for key, value in links_axes.iteritems():
        line = key.split('-')
        # Test to remove cycle
        if line[0] != line[1]:
            line.append(value)
            sankey.append(line)
    return sankey


def format_data_for_histogram(links_axes):
    histo = {}
    axes_names = list(set([(ink.split('-')[0]) for ink in links_axes]))
    [histo.update({name: []}) for name in axes_names]
    for key, value in links_axes.iteritems():
        line = key.split('-')
        # Test to remove cycle
        if line[0] != line[1]:
            temp = []
            temp.append(line[1])
            temp.append(value)
            histo[line[0]].append(temp)
    return histo


def format_data_for_multi_histogram(links_axes):
    axes_names = list(set([(ink.split('-')[0]) for ink in links_axes]))
    array_histo = []
    header = ['Axe Name']
    for name in axes_names:
        header.append(name)
    array_histo.append(header)
    for name in axes_names:
        line = []
        line.append(name)
        for other in axes_names:
            conc = name+'-'+other
            line.append(links_axes[conc])
        array_histo.append(line)
    return array_histo


def format_data_for_tree_layout(links_axes):
    # dendogram with D3
    "TODO"


def load_all_records_file():
    file_json = "/Users/ckc/Documents/Projets/pubMed_toos/crchum_research_axe/backup/all_records.json"
    with open(file_json) as data_file:
        all_records = json.load(data_file)
    return all_records


def parseFromMedlineFile():
    input = open("gilles soulez MEDLINE.txt")
    records = Medline.parse(input)
    records = list(records)
    print records[0]
    print "++++++++++++++++++++++++++++++++++++"
    print "len Records: ", len(records)
    print "++++++++++++++++++++++++++++++++++++"
    return records
