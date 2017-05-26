import vcf


def test_parse_major_minor_na():
    vcf_reader = vcf.Reader(
        filename='tests/integration/data/esp/ESP6500SI-V2-SSA137.GRCh38-liftover.chrX.snps_indels.vcf'
    )

    for record in vcf_reader:
        assert len(record.INFO['GTS']) == len(record.INFO['GTC'])

        genotype_alleles = dict(list(zip(record.INFO['GTS'],
                                         record.INFO['GTC'])))

        na_found = False
        for gt, count in list(genotype_alleles.items()):
            if len(gt) == 1:
                na_found = True
                break
        if na_found:
            break

    assert na_found
