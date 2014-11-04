import logging
import os
import re
import time

import vcf

from hope.domain.features.factory import make_feature
from hope.services.esp import esp
from hope.services.mrs import mrs_search


_log = logging.getLogger(__name__)

# TODO: Cache the parsing function. Perhaps a file-based cache is better?
# TODO: Parsing the ESP data should happen here as it's domain specific. It must
#       still be cached.


class EspFeatureProvider(object):
    def get_features(self, uniprot_ac_code):
        _log.info("Getting features for '{}' from ESP".format(uniprot_ac_code))
        assert uniprot_ac_code is not None
        # TODO: assert that uniprot_ac_code is a uniprot ac code.

        esp_filenames = esp.download()
        parsed_esp_filename = self._parse_esp_files(esp_filenames)
        assert os.path.exists(parsed_esp_filename)

        with open(parsed_esp_filename, 'r') as f:
            lines = filter(lambda l: l.startswith(uniprot_ac_code),
                           f.readlines())

        features = []
        for line in lines:
            fields = line.split(',')

            pos = int(fields[1])

            # ESP source is unclear which field is mutant/wildtype, in
            # 605835 cases, field[2] is mutant, in 214 cases, field[3] is
            # mutant. No way to see the difference except check sequence,
            # sigh..  Minimise error-vs-work ratio: pick 2
            #
            # TODO: Is the above comment still true
            # TODO: The java code was checking if the mutant value equals
            #       'synonymous', but there are no entries with that value.
            mutant = fields[2].split('=')[1].split(';')[0]

            # Use genome coordinate as featureID
            feature_id = fields[4]

            # Get population distribution in Note for later parsing
            # TODO: Later parsing by what?
            # TODO: Why not use population distribution as with other
            #       features?
            desc = '\t'.join(fields[5:])

            feature = make_feature("ESP_VARIANT", pos, pos, 'esp',
                                   note=desc, properties={
                                       'feature_id': feature_id,
                                       'mutant': mutant})

            if feature is not None:
                features.append(feature)
        return features

    def _parse_esp_files(self, filenames):
        # If the parsed data file already exists and is not older than a year,
        # return its path.
        output_filename = os.path.join(esp.output_dir, 'parsed_esp_data.txt')
        if os.path.exists(output_filename):
            mtime = os.path.getmtime(output_filename)
            ntime = time.time()
            if ntime - mtime < 31536000:  # one year
                return output_filename

        # Process the raw ESP files and write the results to the output file
        output = '\n'.join(map(lambda f: self._process_esp_file(f), filenames))
        with open(output_filename, 'w') as of:
            of.write(output)
        return output_filename

    # TODO: Ugly function. Clean up.
    # TODO: Without caching this function is extremely slow. I suspect this is
    #       because of two things:
    #       1. the vcf files are large - it's just a lot of data
    #       2. many, many calls are made to mrs
    #       The calls to mrs are particularly a problem because after a while
    #       they start timing out.
    def _process_esp_file(self, filename):
        _log.debug("Processing '{}'".format(filename))

        assert os.path.exists(filename)

        output = []

        vcf_reader = vcf.Reader(filename=filename)
        for record in vcf_reader:
            _log.debug("Processing base '{}:{}'".format(record.CHROM,
                                                        record.POS))

            # FunctionGVS
            # Skip lines with non-coding mutations.
            if 'coding-synonymous' in record.INFO['FG'] or \
               'missense' in record.INFO['FG']:
                _log.debug("Skipping '{}-{}': non-coding mutation".format(
                           record.CHROM, record.POS))
                continue

            # AverageSampleReadDepth
            # Read-depth histogram shows huge gaussian at 50+-20 with smaller
            # bulge at 30+-10 use 30 as rough, conservative cutoff.
            if record.INFO['DP'] <= 30:
                _log.debug("Skipping '{}-{}': read depth '{}' too low".format(
                           record.CHROM, record.POS, record.INFO['DP']))
                continue

            # Uniprot accession code
            # The id field contain the entry name. Translate this to the
            # uniprot accession code using mrs.
            #
            # Example ac_lines:
            #   "AC   Q3ZCM7; Q5SQX9; Q8WZ78;\n"
            #
            # Multiple lines can exist for a single id.
            #
            # The accession code is always the first one given.
            if record.INFO['GS'][0] is None:
                _log.debug(("Skipping '{}-{}': uniprot accession code not " +
                            "found for '{}'").format(
                                record.CHROM, record.POS,
                                record.INFO['GS'][0]))
                continue
            results = mrs_search.call('FindBoolean', 'uniprot',
                                      {'operation': 'EQ',
                                       'index': 'dr',
                                       'value': record.INFO['GS']},
                                      0, 5)
            if len(results) == 0:
                _log.debug(("Skipping '{}-{}': uniprot accession code not " +
                            "found for '{}'").format(
                                record.CHROM, record.POS,
                                record.INFO['GS'][0]))
                continue

            id_ = results[0]['hits'][0]['id']
            ac_lines = mrs_search.call(
                'GetEntryLinesMatchingRegularExpression', 'uniprot', id_,
                '^AC')
            uniprot_ac_code = ac_lines[5:11]

            # Extract the other fields
            # TODO: The java code failed to get pos len. It was using
            #       HGVS_CDNA_VAR but it looks like it's in HGVS_PROTEIN_VAR.
            #       Likewise, the java code regex for HGVS_PROTEIN_VAR fails
            #       to extract the wildtype and mutant. This needs some
            #       serious testing.
            rs_id = record.ID if record.ID is not None else '-'

            # Alleles
            if len(record.ALT) < 1:
                _log.debug("Skipping '{}-{}': less than two alleles".format(
                           record.CHROM, record.POS))
                continue

            if len(record.ALT) > 2:
                _log.debug("Skipping '{}-{}': more than two alleles".format(
                           record.CHROM, record.POS))
                continue

            mi_allele = record.ALT[0]
            mi_allele_count = record.INFO['TAC'][0]
            ma_allele = record.REF
            ma_allele_count = record.INFO['TAC'][1]

            # Genotype alleles

            # minor-minor / minor-major / major-major / minor-NA / major-NA
            # (NA variant for X-chromosomal SNPs in males)
            # TODO: The java code parses the NA allele types even though other
            #       comments don't indicate this will be done. It also takes
            #       array default values implicitly when they aren't parsed.

            assert len(record.INFO['GTS']) == len(record.INFO['GTC'])

            genotype_alleles = dict(zip(record.INFO['GTS'],
                                        record.INFO['GTC']))
            mi_na = None
            mi_na_count = None
            ma_na = None
            ma_na_count = None
            mi_mi = None
            mi_mi_count = None
            ma_ma = None
            ma_ma_count = None
            mi_ma = None
            mi_ma_count = None
            for gt, count in genotype_alleles.iteritems():
                if len(gt) == 1:
                    if gt[0] == mi_allele:
                        mi_na = gt
                        mi_na_count = count
                    else:
                        ma_na = gt
                        ma_na_count = count
                else:
                    if gt[0] == gt[1]:
                        if gt[0] == mi_allele:
                            mi_mi = gt
                            mi_mi_count = count
                        else:
                            ma_ma = gt
                            ma_ma_count = count
                    else:
                        mi_ma = gt
                        mi_ma_count = count

            # TODO: The java code sets aa_change to synonymous if it's None,
            # but I don't think this can happen anymore.
            assert record.INFO['HGVS_PROTEIN_VAR'][0] is not None

            m = re.search(r'p\.\(([A-Z])([0-9]+)([A-Z])\)',
                          record.INFO['HGVS_PROTEIN_VAR'][0])
            if not m:
                _log.debug(("Mutation and position not found in '{}'." +
                            "Skipping {}:{}").format(record.CHROM, record.POS))
                continue
            aa_change = '{};{}'.format(m.group(1), m.group(3))
            pos = m.group(2)

            counts = '{},{},{},{},{},{},{},{},{},{},{},{},{},{}'.format(
                mi_allele, mi_allele_count, ma_allele, ma_allele_count,
                mi_mi, mi_mi_count, ma_ma, ma_ma_count,
                mi_ma, mi_ma_count,
                mi_na, mi_na_count, ma_na, ma_na_count)
            out_line = ('{uniprot_ac_code},{pos},synonymous={aa_change},' +
                        '{base},{rs_id},{counts}').format(
                            uniprot_ac_code=uniprot_ac_code,
                            pos=pos, aa_change=aa_change,
                            base=record.CHROM + str(record.POS),
                            rs_id=rs_id, counts=counts)
            output.append(out_line)
        return '\n'.join(output)
