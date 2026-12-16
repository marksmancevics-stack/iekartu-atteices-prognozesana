from pathlib import Path
import pandas as pd

# Faila ceļus veidoju no šī skripta atrašanās vietas, lai to varētu palaist no jebkuras mapes.
MAPE = Path(__file__).resolve().parent
IEEJAS_FAILS = MAPE / "dati" / "ai4i2020.csv"
IZEJAS_FAILS = MAPE / "tirs.csv"

SKAITLISKAS_KOLONNAS = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
    "Machine failure",
    "TWF",
    "HDF",
    "PWF",
    "OSF",
    "RNF",
]

ATTEICES_KOLONNAS = ["TWF", "HDF", "PWF", "OSF", "RNF"]
IEVADES_KOLONNAS = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]


def main():
    if not IEEJAS_FAILS.exists():
        raise FileNotFoundError(
            "Nav atrasts dati/ai4i2020.csv. Ievieto oriģinālo CSV failu mapē dati/."
        )

    # CSV failam sākumā ir BOM simbols, tāpēc izmantoju utf-8-sig, lai pirmās kolonnas nosaukums būtu pareizs.
    dati = pd.read_csv(IEEJAS_FAILS, encoding="utf-8-sig")
    rindu_sakuma = len(dati)

    obligatas_kolonnas = IEVADES_KOLONNAS + ["Machine failure"] + ATTEICES_KOLONNAS
    trukst = [kolonna for kolonna in obligatas_kolonnas if kolonna not in dati.columns]
    if trukst:
        raise ValueError(f"CSV failā trūkst nepieciešamo kolonnu: {', '.join(trukst)}")

    # Katram ierakstam jābūt atsevišķam mērījumam, tāpēc pilnīgi vienādus ierakstus atstāju tikai vienu reizi.
    dati = dati.drop_duplicates().copy()
    dublikatu_skaits = rindu_sakuma - len(dati)

    # Temperatūras, ātruma, griezes momenta un atteiču laukiem jābūt skaitļiem, tāpēc pārbaudu un pārveidoju to tipus.
    for kolonna in SKAITLISKAS_KOLONNAS:
        dati[kolonna] = pd.to_numeric(dati[kolonna], errors="coerce")

    # Modelim vajadzīgi visi sensoru mērījumi un pareiza atbilde, tāpēc rindas ar tukšām vērtībām šajos laukos izņemu.
    rindas_pirms_tuksumu_parbaudes = len(dati)
    dati = dati.dropna(subset=IEVADES_KOLONNAS + ["Machine failure"] + ATTEICES_KOLONNAS).copy()
    tukso_rindu_skaits = rindas_pirms_tuksumu_parbaudes - len(dati)

    # UCI aprakstā Machine failure ir 1, ja ir vismaz viens atteices veids, tāpēc atzīmēju rindas, kur šie lauki nesakrīt.
    atteice_no_veidiem = (dati[ATTEICES_KOLONNAS].sum(axis=1) > 0).astype(int)
    pretrunigas_rindas = dati["Machine failure"].astype(int) != atteice_no_veidiem
    pretrunu_skaits = int(pretrunigas_rindas.sum())

    # Pretrunīgām rindām nav droši izdomāt pareizo atbildi, tāpēc tās izņemu no apmācības datiem.
    dati = dati.loc[~pretrunigas_rindas].copy()

    # ID un piecu atteices veidu kolonnas nav modeļa ievaddati, jo tās nav sensora mērījumi un var atklāt atbildi.
    tirie_dati = dati[IEVADES_KOLONNAS + ["Machine failure"]].copy()

    tirie_dati.to_csv(IZEJAS_FAILS, index=False)

    print(f"Rindu skaits sākumā: {rindu_sakuma}")
    print(f"Pilnu dublikātu noņemts: {dublikatu_skaits}")
    print(f"Rindu ar tukšām vajadzīgajām vērtībām noņemts: {tukso_rindu_skaits}")
    print(f"Rindu ar pretrunīgu atteices atzīmi noņemts: {pretrunu_skaits}")
    print(f"Rindu skaits pēc tīrīšanas: {len(tirie_dati)}")
    print(f"Saglabāts fails: {IZEJAS_FAILS.name}")


if __name__ == "__main__":
    main()
