from typing import List, Dict, Optional, Union

import h5py


class DbnsfpService:
    def __init__(self, hdf5_path: Optional[str] = None):
        self._hdf5_path = hdf5_path

    @property
    def hdf5_path(self):
        return self._hdf5_path

    @hdf5_path.setter
    def hdf5_path(self, hdf5_path: str):
        self._hdf5_path = hdf5_path

    def get_data(self, uniprot_ac: str) -> List[Dict[str, Union[str, float, int]]]:

        with h5py.File(self._hdf5_path, 'r') as f5:
            uniprot_group = f5["uniprot"]

            if not uniprot_ac in uniprot_group:
                return []

            data = []
            entry_group = uniprot_group[uniprot_ac]
            for position_key in entry_group:
                for alternative_amino_acid_letter in entry_group[position_key]:
                    attrs = entry_group[position_key][alternative_amino_acid_letter].attrs

                    data.append(dict(attrs))

            return data


dbnsfp = DbnsfpService()
