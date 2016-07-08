from ConfigParser import SafeConfigParser

from hope.models.blast_hit import BlastHit

# TODO: Add logging
# TODO: Do all these classes belong here? Maybe factories.py?
#       something-else.py?
# TODO: Could possibly use Specification pattern for the business rules.


class Report(object):
    def __init__(self, job, report_renderer_factory):
        self._job = job
        self._report_renderer_factory = report_renderer_factory
        self._sections = []

    def add_section(self, section):
        self._sections.append(section)

    def render(self, renderer_type):
        # Get renderer
        # TODO: This line is too long. Rename methods.
        if not self._report_renderer_factory.is_valid_renderer_type(renderer_type):
            raise ValueError("Type '{}' not supported".format(renderer_type))
        renderer = self._report_renderer_factory.get_renderer(renderer_type)

        # Render
        # TODO: Make a note that in Report, render always returns a string.
        result = ""
        result += renderer.render_begin()
        for section in self._sections:
            # TODO: Note that section.render returns a list of the render
            # result for each element.
            for rendering in section.render(renderer):
                result += rendering
        result += renderer.render_end()
        return result


class ReportFactory(object):
    def __init__(self, job, report_renderer_factory):
        self._report = Report(job_id, report_renderer_factory)
        # The order the section factories are added is the order the sections
        # are shown in the report.
        self._section_factories = []
        self._section_factories.append(MethodSectionFactory(job))
        self._section_factories.append(AminoAcidSectionFactory(job))
        self._section_factories.append(ContactsSectionFactory(job))
        self._section_factories.append(StructureSectionFactory(job))
        self._section_factories.append(VariantsSectionFactory(job))
        self._section_factories.append(ConservationSectionFactory(job))
        self._section_factories.append(DomainsSectionFactory(job))
        self._section_factories.append(MotifsSectionFactory(job))
        self._section_factories.append(ModificationsSectionFactory(job))
        self._section_factories.append(AminoAcidPropertiesSectionFactory(job))
        self._section_factories.append(ImagesSectionFactory(job))
        self._section_factories.append(MoviesSectionFactory(job))
        self._section_factories.append(CitationSectionFactory(job))

    def create(self):
        for section_factory in self._section_factories:
            # Only include section factories for sections that are required for
            # the report for the given job.
            if section_factory.is_required():
                section = section_factory.make_section()
                self._report.add_section(section)
        return self._report


class Section(object):
    def __init__(self, title):
        self._title = title
        self._score = 0
        self._elements = []

    @property
    def title(self):
        return self._title

    @property
    def score(self):
        return self._score

    def add(self, element):
        self._elements.append(element)

    def adjust_score(self, change):
        self._score += change

    def render(self, renderer):
        """
        Renders the section

        First the section itself is renderered, then each element within the
        section.
        """
        renderings = []
        renderings.append(renderer.render_section(self))
        for element in self._elements:
            renderings.append(element.render(renderer))
        return renderings


# TODO: Elements need getters
# TODO: Is this base class needed. If so make sure children call super
class Element(object):
    def render(self, renderer):
        raise NotImplemented


class Text(object):
    # TODO: hardcoded path
    ini = SafeConfigParser()
    ini.read('/home/jon/projects/jonblack/hope-flask/hope/report/content_text.ini')

    def __init__(self, section, option, *args):
        self._section = section
        self._option = option
        self._args = args

    @property
    def text(self):
        text = Text.ini.get(self._section, self._option)
        if len(self._args) > 0:
            text = text.format(*self._args)
        return text

    def render(self, renderer):
        return renderer.render_text(self)


class Link(object):
    def __init__(self, text, url):
        self._text = text
        self._url = url

    @property
    def text(self):
        return self._text

    @property
    def url(self):
        return self._url

    def render(self, renderer):
        return renderer.render_link(self)


class SpLink(Link):
    url_base = "http://www.uniprot.org/uniprot/"

    def __init__(self, swissprot_id):
        url = SpLink.url_base + swissprot_id
        super(self.__class__, self).__init__(swissprot_id, url)

    def render(self, renderer):
        # Doesn't require a concrete renderer method in the renderer
        return super(self.__class__, self).render(renderer)


class PdbLink(Link):
    url_base = "http://pdb.rcsb.org/pdb/explore/explore.do?structureId="

    def __init__(self, pdb_id):
        url = PdbLink.url_base + pdb_id
        super(self.__class__, self).__init__(pdb_id, url)

    def render(self, renderer):
        # Doesn't require a concrete renderer method in the renderer
        return super(self.__class__, self).render(renderer)


class Image(object):
    def __init__(self, uri):
        self._uri = uri

    @property
    def uri(self):
        return self._uri

    def render(self, renderer):
        return renderer.render_image(self)


# TODO: Is this really needed. Duck-typing might help reduce code.
class SectionFactory(object):
    def __init__(self, job):
        self._job = job

    # TODO: Am I overriding the class method correctly?
    @classmethod
    def is_required(cls, job):
        """
        Returns True if this section is required in the output; false
        otherwise.

        Some jobs will result in sections that contain no data, so those
        sections shouldn't be shown in the report. By default it's assumed that
        a section is required because some sections always have data.
        """
        return True

    def make_section(self, title):
        raise NotImplemented

# TODO: Could use Specification pattern for all these rules.

class MethodSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Method")

        pdb_blast_hit = self._job.get_blast_hit("pdb")
        if pdb_blast_hit:
            if pdb_blast_hit.get_hit_type() == BlastHit.HitType.template:
                section.add(Text('method', 'model'))
                # TODO: Find out what this is doing and make it a single
                # function in BlastHit.
                if pdb_blast_hit.get_identity() - pdb_blast_hit.get_required_identity() < 5:
                    section.add(Text('method', 'low_identity'))
                section.add(Text('method', 'template'))
                section.add(PdbLink(pdb_blast_hit.get_accession_code()))
                su_blast_hit = self._job.get_blast_hit("swissprot")
                if su_blast_hit:
                    section.add(Text('method', 'uniprot'))
                    section.add(SpLink(su_blast_hit.get_accession_code()))
            elif pdb_blast_hit.get_hit_type() == BlastHit.HitType.template:
                section.add(Text('method', 'structure'))
                section.add(Text('method', 'pdb'))
                section.add(PdbLink(pdb_blast_hit.get_accession_code()))
                if su_blast_hit:
                    section.add(Text('method', 'uniprot_annotation'))
                    section.add(SpLink(su_blast_hit.get_accession_code()))
            else:
                raise ValueError("Unexpected BLAST hit type: '{}'".format(
                    pdb_blast_hit.get_hit_type()))
        else:
            section.add(Text('method', 'no_structure'))
            su_blast_hit = self._job.get_blast_hit('swissprot')
            if su_blast_hit:
                section.add(Text('method', 'uniprot'))
                section.add(SpLink(su_blast_hit.get_accession_code()))
        return section


class AminoAcidSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section('Amino Acids')

        wld = self._job.wildtype
        mut = self._job.mutant
        pos = self._job.position

        section.add(Text('amino_acid', 'info', wld.name, mut.name, pos))
        section.add(Text('amino_acid', 'figure'))
        section.add(Image('images/aa/' + wld.code + '.jpg'))
        section.add(Image('images/mutation_arrow.jpg'))
        section.add(Image('images/aa/' + mut.code + '.jpg'))

        if wld.charge != mut.charge or \
           wld.hydrophobicity != mut.hydrophobicity or \
           wld.size != mut.size:
            section.add(Text('amino_acid', 'differences'))

            if mut.size < wld.size:
                section.add(Text('amino_acid', 'smaller'))
            elif mut.size > wld.size:
                section.add(Text('amino_acid', 'bigger'))

            section.add(
                Text('amino_acid', 'charge', wld.charge.name, mut.charge.name)
            )

            if wld.hydrophobicity.value != mut.hydrophobicity.value:
                if wld.letter != 'G' or mut.letter != 'G':
                    if wld.hydrophobicity.value > mut.hydrophobicity.value:
                        section.add(Text('amino_acid', 'wld_more_hydrophobic'))
                    else:
                        section.add(Text('amino_acid', 'mut_more_hydrophobic'))

            if mut.code == 'SEC' or mut.code == 'PYL':
               section.add(Text('amino_acid', 'unnatural_mutant'))

        section.add(Text('amino_acid', 'explain_report'))
        return section


class ActiveSiteSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        # TODO: sequence source should be an enum
        # XXX: Using first feature. See Issue #80
        features = job.find_features(job.position, 'ACT_SITE')
        return True if features else False

    def make_section(self):
        section = Section('Active Site')
        section.add(Text('active_site', 'active_site'))
        return section


class ContactsSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section('Contacts')
        section = self._process_metal_contacts(section)
        section = self._process_disulfide_bridges(section)
        section = self._process_ligand_contacts(section)
        section = self._process_dna_interactions(section)
        section = self._process_nucleotide_interactions(section)
        section = self._process_hydrogen_bonds(section)
        section = self._process_bindings_sites(section)
        section = self._process_cross_links(section)
        section = self._process_salt_bridges(section)
        section = self._process_lipid_contacts(section)
        section = self._process_multimer_contacts(section)
        return section

    def _process_metal_contacts(section):
        pos = self._job.position

        # XXX: Using first feature. See Issue #80
        metals = self._job.find_features(pos, 'METAL')
        ca_binds = self._job.find_features(pos, 'CA_BIND')
        cm_contacts = self._job.find_features(pos, 'CYSTEINE_METAL_CONTACT')

        # TODO: Not the most elegant; probably not fast either.
        if not metals and not ca_binds and not cm_contacts:
            if self._job.find_features(pos - 1, 'METAL') or \
               self._job.find_features(pos + 1, 'METAL') or \
               self._job.find_features(pos - 1, 'CA_BIND') or \
               self._job.find_features(pos + 1, 'CA_BIND') or \
               self._job.find_features(pos - 1, 'CYSTEINE_METAL_CONTACT') or \
               self._job.find_features(pos + 1, 'CYSTEINE_METAL_CONTACT'):
                section.add(Text('contacts', 'metal_neighbour'))
        else:
            if ca_binds:
                note = "Calcium"
            elif cm_contacts:
                note = cm_contacts[0].get_metadata('note')
            elif metals:
                note = metals[0].get_metadata('note')
            else:
                note = "unspecified metal"

            if cm_contacts:
                section.add(Text('contacts', 'cysteine_metal', note))
            elif metals:
                if metals[0].source == 'whatif':
                    if metals[0].get_metadata('score') > 0.24:
                        section.add(Text('contacts', 'metal_whatif'))
                elif metals[0].source == 'uniprot':
                    section.add(Text('contacts', 'metal_uniprot'))

            wld = self._job.wildtype
            mut = self._job.mutant

            if wld.size != mut.size:
                # TODO: This is duplicated from amino_acid.
                if mut.size < wld.size:
                    section.add(Text('amino_acid', 'smaller'))
                elif mut.size > wld.size:
                    section.add(Text('amino_acid', 'bigger'))
                section.add(Text('contacts', 'metal_size_differs', note))

            if wld.charge != mut.charge:
                section.add(Text('contacts', 'charges_differ', note))
                section.add(Text('amino_acid', 'charge', wld.charge.name,
                                 mut.charge.name))
                if wld.charge == Charge.NEGATIVE:
                    if mut.charge == Charge.NEUTRAL:
                        section.add(Text('contacts', 'lost_negative_charge',
                                         note))
                    else:
                        section.add(Text('contacts', 'intro_positive_charge',
                                         note))
                elif wld.charge == Charge.NEUTRAL:
                    if mut.charge == Charge.NEGATIVE:
                        section.add(Text('contacts', 'disturb_interaction',
                                         note))
                    else:
                        section.add(Text('contacts', 'intro_positive_charge',
                                         note))
                elif wld.charge == Charge.POSITIVE:
                    section.add(Text('contacts', 'disturb_interaction', note))

            if wld.code == 'Cys' and 'iron' in note:
                section.add(Text('contacts', 'fes_disturbed'))

        return section

    def _process_disulfide_bridges(section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        disulfides = self._job.find_features(pos, 'METAL')

        if not disulfides:
            disulfides = self._job.find_features(pos - 1, 'METAL')
            disulfides.extend(self._job.find_features(pos + 1, 'METAL'))

            if disulfides:
                # TODO: This is a common condition. Function?
                if wld.charge != mut.charge or \
                   wld.hydrophobicity != mut.hydrophobicity or \
                   wld.size != mut.size:
                    section.add(Text('contacts', 'ss_bridge_neighbour'))

        else:
            # XXX: The source of the feature matters. Due to issue #80 we may
            # not be selecting the most optimal.
            disulfide = disulfide[0]
            if disulfide.source == 'whatif':
                section.add(Text('contacts', 'ss_bridge_whatif'))
            elif disulfide.source == 'uniprot':
                section.add(Text('contacts', 'ss_bridge_uniprot'))

        # TODO: This is a common condition. Function?
        if wld.charge != mut.charge or \
           wld.hydrophobicity != mut.hydrophobicity or \
           wld.size != mut.size:
            section.add(Text('contacts', 'aa_prop_differ'))

        return section

    def _process_ligand_contacts(section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        ligands = self._job.find_features(pos, 'LIGAND')

        if not ligands:
            ligands = self._job.find_features(pos - 1, 'LIGAND')
            ligands.extend(self._job.find_features(pos + 1, 'LIGAND'))
            # TODO: This is a common condition. Function?
            if wld.charge != mut.charge or \
               wld.hydrophobicity != mut.hydrophobicity or \
               wld.size != mut.size:
                section.add(Text('contacts', 'ligand_neighbour'))
        else:
            ligand = ligands[0]
            if ligand.source == 'whatif':
                section.add(Text('contacts', 'ligand_whatif'))
                # TODO: hardcoded url
                url = "http://ligand-expo.rcsb.org/pyapps/ldHandler.py?formid=cc-index-search&target={}&operation=ccid".format(ligand.get_metadata('note'))
                section.add(Link(ligand.get_metadata('note'), url))

            # TODO: This is a common condition. Function?
            if wld.charge != mut.charge or \
               wld.hydrophobicity != mut.hydrophobicity or \
               wld.size != mut.size:
                section.add(Text('contacts', 'ligand_aa_prop_differ'))

        return section

    def _process_dna_interactions(section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        p_nucleics = self._job.find_features(pos, 'PROTEIN_NUCLEIC')
        dna_binds = self._job.find_features(pos, 'DNA_BIND')

        if p_nucleics or dna_binds:
            p_nucleics = self._job.find_features(pos - 1, 'PROTEIN_NUCLEIC')
            p_nucleics.extend(self._job.find_features(pos + 1, 'PROTEIN_NUCLEIC'))
            dna_binds = self._job.find_features(pos - 1, 'DNA_BIND')
            dna_binds.extend(self._job.find_features(pos + 1, 'DNA_BIND'))

            if p_nucleics or dna_binds:
                # TODO: This is a common condition. Function?
                if wld.charge != mut.charge or \
                   wld.hydrophobicity != mut.hydrophobicity or \
                   wld.size != mut.size:
                    section.add(Text('contacts', 'dna_int_neighbour'))
        elif p_nucleics:
            # XXX: The source of the feature matters. Due to issue #80 we may
            # not be selecting the most optimal.
            p_nucleic = p_nucleic[0]
            if p_nucleic.source != 'whatif' or \
               p_nucleic.get_metadata('score') >= 0.25:
                # TODO: This is a common condition. Function?
                if wld.charge != mut.charge or \
                   wld.hydrophobicity != mut.hydrophobicity or \
                   wld.size != mut.size:
                    section.add(Text('contacts', 'dna_int_aa_prop_differ'))
                    if dna_binds:
                        dna_bind = dna_binds[0]
                        section.add(Text('contacts', 'dna_int_uniprot',
                                         dna_bind.get_metadata('note')))
                    elif p_nucleic:
                        section.add(Text('contacts', 'dna_int_whatif'))
        return section

    def _process_nucleotide_interactions(section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        np_binds = self._job.find_features(pos, 'NP_BIND')

        if not np_binds:
            np_binds = self._job.find_features(pos - 1, 'NP_BIND')
            np_binds.extend(self._job.find_features(pos + 1, 'NP_BIND'))
            if np_binds:
                section.add(Text('contacts', 'nuc_int_neighbour'))
        else:
            # TODO: This is a common condition. Function?
            if wld.charge != mut.charge or \
               wld.hydrophobicity != mut.hydrophobicity or \
               wld.size != mut.size:
                np_bind = np_bind[0]
                section.add(Text('contacts', 'nuc_int_aa_prop_differ',
                                 np_bind.get_metadata('note')))

    def _process_hydrogen_bonds(section):
        pass

    def _process_bindings_sites(section):
        pass

    def _process_cross_links(section):
        pass

    def _process_salt_bridges(section):
        pass

    def _process_lipid_contacts(section):
        pass

    def _process_multimer_contacts(section):
        pass


class StructureSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section


class VariantsSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section


class ConservationSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section


class DomainsSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section


class MotifsSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section


class ModificationsSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section


class AminoAcidPropertiesSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section


class ImagesSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section


class MoviesSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section


class CitationSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    @classmethod
    def is_required(cls, job):
        raise NotImplemented

    def make_section(self):
        section = Section(title)
        raise NotImplemented
        return section
