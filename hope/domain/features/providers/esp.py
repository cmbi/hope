import logging
import os
import re
import time
from threading import Thread

import vcf

from hope.domain.factory import make_point_feature
from hope.services.esp import esp
from hope.services.mrs import mrs_search


_log = logging.getLogger(__name__)


class _EspWorkerThread(Thread):
    def __init__(self, filename):
        Thread.__init__(self)

        self.filename = filename
        self.output = ''

    def run(self):
        self.output = EspFeatureProvider._process_esp_file(self.filename)

    def join(self):
        Thread.join(self)
        return self.output

class EspFeatureProvider(object):
    @staticmethod
    def get_features(uniprot_ac_code):
        _log.info("Getting features for '{}' from ESP".format(uniprot_ac_code))
        assert uniprot_ac_code is not None

#        esp_filenames = esp.download()
#        parsed_esp_filename = EspFeatureProvider._parse_esp_files(esp_filenames)
        parsed_esp_filename = os.path.join(esp.output_dir, 'parsed_esp_data.txt')
        assert os.path.exists(parsed_esp_filename)

        _log.debug(f"looking for {uniprot_ac_code} in {parsed_esp_filename}")

        with open(parsed_esp_filename, 'r') as f:
            lines = [l for l in f.readlines() if l.startswith(uniprot_ac_code)]

        features = []
        for line in lines:
            fields = line.split(',')

            pos = int(fields[1])

            # ESP source is unclear which field is mutant/wildtype, in
            # 605835 cases, field[2] is mutant, in 214 cases, field[3] is
            # mutant. No way to see the difference except check sequence,
            # sigh..  Minimise error-vs-work ratio: pick 2
            mutant = fields[2].split('=')[1].split(';')[0]

            # Use genome coordinate as featureID
            feature_id = fields[4]

            # Get population distribution in Note for later parsing
            pop_dist = '\t'.join(fields[5:])

            feature = make_point_feature('ESP_VARIANT', 'esp', pos)
            feature['pop_dist'] = pop_dist
            feature['feature_id'] = feature_id
            feature['mutant'] = mutant

            if feature is not None:
                features.append(feature)
        return features

    @staticmethod
    def _parse_esp_files(filenames):
        # If the parsed data file already exists and is not older than a year,
        # return its path.
        output_filename = os.path.join(esp.output_dir, 'parsed_esp_data.txt')
        if os.path.exists(output_filename):
            mtime = os.path.getmtime(output_filename)
            ntime = time.time()
            if ntime - mtime < 31536000:  # one year
                return output_filename

        # Process the raw ESP files
        workers = [_EspWorkerThread(f) for f in filenames]
        for worker in workers:
            worker.start()

        # Write the results to the output file
        output = '\n'.join([worker.join() for worker in workers])
        with open(output_filename, 'w') as of:
            of.write(output)
        return output_filename

    @staticmethod
    def _process_esp_file(filename):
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
            if 'GS' not in record.INFO or record.INFO['GS'][0] is None:
                _log.debug(("Skipping '{}-{}': uniprot accession code not " +
                            "found for '{}'").format(
                                record.CHROM, record.POS,
                                record.INFO['GS'][0]))
                continue
            results = mrs_search.call('FindBoolean', 'uniprot',
                                      {'operation': 'EQ',
                                       'index': 'dr',
                                       'value': record.INFO['GS'][0]},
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

            assert len(record.INFO['GTS']) == len(record.INFO['GTC'])

            genotype_alleles = dict(list(zip(record.INFO['GTS'],
                                             record.INFO['GTC'])))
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
            for gt, count in list(genotype_alleles.items()):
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
