from __future__ import annotations

import contextlib
from pathlib import Path

from coffea.jetmet_tools import CorrectedJetsFactory, CorrectedMETFactory, JECStack
from coffea.lookup_tools import extractor

jec_name_map = {
    "JetPt": "pt",
    "JetMass": "mass",
    "JetEta": "eta",
    "JetA": "area",
    "ptGenJet": "pt_gen",
    "ptRaw": "pt_raw",
    "massRaw": "mass_raw",
    "Rho": "event_rho",
    "METpt": "pt",
    "METphi": "phi",
    "JetPhi": "phi",
    "UnClusteredEnergyDeltaX": "MetUnclustEnUpDeltaX",
    "UnClusteredEnergyDeltaY": "MetUnclustEnUpDeltaY",
}


def jet_factory_factory(files):
    ext = extractor()
    print(files)
    with contextlib.ExitStack() as stack:
        real_files = [stack.enter_context(Path(f"data/{f}")) for f in files]
        for file in real_files:
            print(file)
            ext.add_weight_sets([f"* * {file}"])
        # ext.add_weight_sets([f"* * {file}" for file in real_files])
        ext.finalize()

    jec_stack = JECStack(ext.make_evaluator())
    return CorrectedJetsFactory(jec_name_map, jec_stack)


jet_factory = {
    "2024mc": jet_factory_factory(
        files=[
            "/jecs/Summer24Prompt24_V5_MC_L1FastJet_AK4PFPuppi.jec.txt",
            "/jecs/Summer24Prompt24_V5_MC_L2Relative_AK4PFPuppi.jec.txt",
            "/jecs/Summer24Prompt24_V5_MC_UncertaintySources_AK4PFPuppi.junc.txt",
            "/jecs/Summer24Prompt24_V5_MC_Uncertainty_AK4PFPuppi.junc.txt",
            # "/jecs/Summer24Prompt24_JRV2_MC_PtResolution_AK4PFPuppi.jr.txt",
            # "/jecs/Summer24Prompt24_JRV2_MC_L2Residual_AK4PFPuppi.jec.txt",
        ],
    ),
    "2024": jet_factory_factory(
        files=[
            "/jecs/Summer24Prompt24_RunDnib1_V5_DATA_L2Relative_AK4PFPuppi.jec.txt",
            "/jecs/Summer24Prompt24_RunDnib1_V5_DATA_L2L3Residual_AK4PFPuppi.jec.txt",
        ],
    ),
}

fatjet_factory = {
    "2024mc": jet_factory_factory(
        files=[
            "/jecs/Summer24Prompt24_V5_MC_L1FastJet_AK8PFPuppi.jec.txt",
            "/jecs/Summer24Prompt24_V5_MC_L2Relative_AK8PFPuppi.jec.txt",
            "/jecs/Summer24Prompt24_V5_MC_UncertaintySources_AK8PFPuppi.junc.txt",
            "/jecs/Summer24Prompt24_V5_MC_Uncertainty_AK8PFPuppi.junc.txt",
            # "/jers/Summer24Prompt24_JRV2_MC_PtResolution_AK8PFPuppi.jr.txt",
            # "/jers/Summer24Prompt24_JRV2_MC_L2Residual_AK8PFPuppi.jec.txt",
        ],
    ),
    "2024": jet_factory_factory(
        files=[
            "/jecs/Summer24Prompt24_RunDnib1_V5_DATA_L2Relative_AK8PFPuppi.jec.txt",
            "/jecs/Summer24Prompt24_RunDnib1_V5_DATA_L2L3Residual_AK8PFPuppi.jec.txt",
        ],
    ),
}

met_factory = CorrectedMETFactory(jec_name_map)


if __name__ == "__main__":
    import argparse
    import gzip

    import cloudpickle

    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument("--output", default="jec_compiled_update.pkl.gz", type=str)
    args = parser.parse_args()

    with gzip.open(args.output, "wb") as fout:
        cloudpickle.dump(
            {
                "jet_factory": jet_factory,
                "fatjet_factory": fatjet_factory,
                "met_factory": met_factory,
            },
            fout,
        )
