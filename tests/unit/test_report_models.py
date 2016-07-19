from mock import MagicMock

from nose.tools import eq_, ok_

# TODO: models in a single module?
from hope.models.job import Job, Sequence, RangeFeature
from hope.models.blast_hit import BlastHit
from hope.report.models import ActiveSiteSectionFactory
from hope.report.models import AminoAcidSectionFactory
from hope.report.models import AminoAcidPropertiesSectionFactory
from hope.report.models import CitationSectionFactory
from hope.report.models import ConservationSectionFactory
from hope.report.models import DomainsSectionFactory
from hope.report.models import ImagesSectionFactory
from hope.report.models import MethodSectionFactory
from hope.report.models import ModificationsSectionFactory
from hope.report.models import MotifsSectionFactory
from hope.report.models import MoviesSectionFactory
from hope.report.models import StructureSectionFactory
from hope.report.models import VariantsSectionFactory
from hope.report.renderers import TestReportRenderer

# TODO: test method names are stupidly long. use packages.

def test_method_section_factory_make_section_no_structure():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = MethodSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 2)
    eq_(renderings[0]['type'], 'section')
    eq_(renderings[0]['title'], 'Method')
    eq_(renderings[1]['type'], 'text')
    ok_("no structural information" in renderings[1]['text'])


def test_method_section_factory_make_section_template():
    pdb_blast_hit = BlastHit('pdb', '1crn')
    pdb_blast_hit.set_hit_type(BlastHit.HitType.template)
    pdb_blast_hit.get_identity = MagicMock(return_value=100)
    pdb_blast_hit.get_required_identity = MagicMock(return_value=100)

    su_blast_hit = BlastHit('swissprot', 'Q59080_9BACL')

    job = Job('ABCDEFG', 5, 'P')
    job.set_blast_hit('pdb', pdb_blast_hit)
    job.set_blast_hit('swissprot', su_blast_hit)

    # Create and render report
    factory = MethodSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 7)
    eq_(renderings[0]['type'], 'section')
    eq_(renderings[1]['type'], 'text')
    eq_(renderings[2]['type'], 'text')
    eq_(renderings[3]['type'], 'text')
    eq_(renderings[4]['type'], 'link')
    eq_(renderings[5]['type'], 'text')
    eq_(renderings[6]['type'], 'link')


def test_amino_acid_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = AminoAcidSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 11)


def test_active_site_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    feature = RangeFeature('ACT_SITE', 'uniprot', 4, 6)
    user_sequence.add_feature(feature)

    factory = ActiveSiteSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 2)


def test_active_site_section_factory_is_required():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    feature = RangeFeature('ACT_SITE', 'uniprot', 4, 6)
    user_sequence.add_feature(feature)
    factory = ActiveSiteSectionFactory(job)
    eq_(factory.is_required(job), True)


def test_active_site_section_factory_is_not_required():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    factory = ActiveSiteSectionFactory(job)
    eq_(factory.is_required(job), False)


def test_structure_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = StructureSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 1)


def test_variants_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = VariantsSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 1)


def test_conservation_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 1)

def test_domains_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = DomainsSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 1)

def test_motifs_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = MotifsSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 1)

def test_modifications_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = ModificationsSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 1)

def test_modifications_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = AminoAcidSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 11)

def test_images_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')
    job.set_images({
        'overview.png': '',
        'grey.png': '',
        'zoom.png': '',
        'zoom2.png': '',
        'zoom3.png': ''
    })

    factory = ImagesSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 11)

def test_movies_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')
    job.set_movies({
        'turning.gif': '',
        'morphing.gif': ''
    })

    factory = MoviesSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 5)

def test_citation_section_factory_make_section():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')

    factory = CitationSectionFactory(job)
    section = factory.make_section()
    renderings = section.render(TestReportRenderer())

    eq_(len(renderings), 7)
