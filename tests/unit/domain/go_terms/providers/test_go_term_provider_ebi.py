import json

from unittest.mock import patch
from nose.tools import ok_

from hope.domain.go_terms.providers.ebi import GoTermProvider

parents_0005230 = """
{
  "_embedded" : {
    "terms" : [ {
      "iri" : "http://purl.obolibrary.org/obo/GO_0015276",
      "label" : "ligand-gated ion channel activity",
      "description" : [ "Enables the transmembrane transfer of an ion by a channel that opens when a specific ligand has been bound by the channel complex or one of its constituent parts." ],
      "annotation" : {
        "database_cross_reference" : [ "Reactome:REACT_22243", "Reactome:REACT_21274", "Reactome:REACT_22390", "Reactome:REACT_21414", "Reactome:REACT_22354" ],
        "has_narrow_synonym" : [ "ionotropic receptor activity" ],
        "has_obo_namespace" : [ "molecular_function" ],
        "id" : [ "GO:0015276" ]
      },
      "synonyms" : null,
      "ontology_name" : "go",
      "ontology_prefix" : "GO",
      "ontology_iri" : "http://purl.obolibrary.org/obo/go",
      "is_obsolete" : false,
      "is_defining_ontology" : true,
      "has_children" : true,
      "is_root" : false,
      "short_form" : "GO_0015276",
      "obo_id" : "GO:0015276",
      "obo_definition_citation" : [{"definition":"Enables the transmembrane transfer of an ion by a channel that opens when a specific ligand has been bound by the channel complex or one of its constituent parts.","oboXrefs":[{"database":"GOC","id":"mtg_transport","description":null,"url":null},{"database":"ISBN","id":"0815340729","description":null,"url":"http://openisbn.com/search.php?q=0815340729&isbn=1/"}]}],
      "obo_xref" : [{"database":"Reactome","id":"REACT_21274","description":"Activation of Edited Kainate receptors, Homo sapiens","url":"http://www.reactome.org/cgi-bin/eventbrowser_st_id?ST_ID=REACT_21274"}, {"database":"Reactome","id":"REACT_22354","description":"Activation of highly calcium permeable nicotinic acetylcholine receptors, Homo sapiens","url":"http://www.reactome.org/cgi-bin/eventbrowser_st_id?ST_ID=REACT_22354"}, {"database":"Reactome","id":"REACT_22243","description":"Activation of highly calcium permeable postsynaptic nicotinic acetylcholine receptors, Homo sapiens","url":"http://www.reactome.org/cgi-bin/eventbrowser_st_id?ST_ID=REACT_22243"}, {"database":"Reactome","id":"REACT_21414","description":"Activation of Ca-permeable Kainate receptors, Homo sapiens","url":"http://www.reactome.org/cgi-bin/eventbrowser_st_id?ST_ID=REACT_21414"}, {"database":"Reactome","id":"REACT_22390","description":"Activation of highly sodium permeable nicotinic acetylcholine receptors, Homo sapiens","url":"http://www.reactome.org/cgi-bin/eventbrowser_st_id?ST_ID=REACT_22390"}],
      "obo_synonym" : [{"name":"ionotropic receptor activity","scope":"hasNarrowSynonym","type":null,"xrefs":[{"database":"GOC","id":"bf","description":null,"url":null},{"database":"GOC","id":"sart","description":null,"url":null}]}],
      "_links" : {
        "self" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276"
        },
        "parents" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/parents"
        },
        "ancestors" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/ancestors"
        },
        "hierarchicalParents" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/hierarchicalParents"
        },
        "hierarchicalAncestors" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/hierarchicalAncestors"
        },
        "jstree" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/jstree"
        },
        "children" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/children"
        },
        "descendants" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/descendants"
        },
        "hierarchicalChildren" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/hierarchicalChildren"
        },
        "hierarchicalDescendants" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/hierarchicalDescendants"
        },
        "graph" : {
          "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0015276/graph"
        }
      }
    } ]
  },
  "_links" : {
    "self" : {
      "href" : "http://www.ebi.ac.uk/ols/api/ontologies/go/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0005230/parents"
    }
  },
  "page" : {
    "size" : 20,
    "totalElements" : 1,
    "totalPages" : 1,
    "number" : 0
  }
}
"""

@patch('hope.services.ebi.go.run')
def test_get_direct_parents_0005230(mock_go):
    mock_go.return_value = json.loads(parents_0005230)
    go_term_provider = GoTermProvider()

    parent_terms = go_term_provider._get_direct_parents('GO:0005230')
    ok_(len(parent_terms) == 1)
