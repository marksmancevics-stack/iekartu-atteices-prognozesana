from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

MAPE = Path(__file__).resolve().parent
DATU_FAILS = MAPE / "tirs.csv"


def main():
    if not DATU_FAILS.exists():
        raise FileNotFoundError("Nav atrasts tirs.csv. Vispirms palaid: python tirisana.py")

    dati = pd.read_csv(DATU_FAILS)
    merkis = "Machine failure"

    # Modelim dod sensoru mērījumus un iekārtas tipu, bet mērķis ir noteikt, vai notiks atteice.
    X = dati.drop(columns=[merkis])
    y = dati[merkis].astype(int)

    # Type ir tekstuāls iekārtas tips, tāpēc to pārveidoju atsevišķās 0/1 kolonnās.
    sagatavosana = ColumnTransformer(
        transformers=[("iekartas_tips", OneHotEncoder(handle_unknown="ignore"), ["Type"])],
        remainder="passthrough",
    )

    # Datus sadalu 75% apmācībai un 25% pārbaudei, saglabājot līdzīgu atteiču īpatsvaru abās daļās.
    X_trenins, X_tests, y_trenins, y_tests = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    # Random Forest izmanto vairākus lēmumu kokus, bet class_weight palīdz ņemt vērā to, ka atteiču ir maz.
    modelis = Pipeline(
        steps=[
            ("sagatavosana", sagatavosana),
            (
                "klasifikators",
                RandomForestClassifier(
                    n_estimators=100,
                    random_state=42,
                    class_weight="balanced",
                ),
            ),
        ]
    )

    modelis.fit(X_trenins, y_trenins)
    prognozes = modelis.predict(X_tests)
    modela_precizitate = accuracy_score(y_tests, prognozes)

    # Bāzes līnija vienmēr izvēlas biežāko atbildi apmācības datos, neizmantojot sensoru rādītājus.
    biezaka_atbilde = y_trenins.mode()[0]
    bazes_prognozes = [biezaka_atbilde] * len(y_tests)
    bazes_precizitate = accuracy_score(y_tests, bazes_prognozes)

    # Kļūdu matricā redzams, cik atteiču modelis pamanīja un cik reižu tas kļūdaini ziņoja par atteici.
    tn, fp, fn, tp = confusion_matrix(y_tests, prognozes, labels=[0, 1]).ravel()
    precizitate_atteicei = precision_score(y_tests, prognozes, zero_division=0)
    atpazito_atteicu_dala = recall_score(y_tests, prognozes, zero_division=0)

    print("\nMODEĻA REZULTĀTI")
    print(f"Ieraksti apmācībai: {len(X_trenins)}")
    print(f"Ieraksti pārbaudei: {len(X_tests)}")
    print(f"Modeļa precizitāte: {modela_precizitate * 100:.2f}%")
    print(f"Bāzes līnijas precizitāte: {bazes_precizitate * 100:.2f}%")
    print(f"Precizitāte atteices prognozēm: {precizitate_atteicei * 100:.2f}%")
    print(f"Atpazīto reālo atteiču daļa: {atpazito_atteicu_dala * 100:.2f}%")
    print(f"Pareizi atpazītas normālas darbības: {tn}")
    print(f"Nepamatotas trauksmes: {fp}")
    print(f"Nepamanītas atteices: {fn}")
    print(f"Pareizi atpazītas atteices: {tp}")

    if modela_precizitate > bazes_precizitate:
        print("Secinājums: modelis pārspēj bāzes līniju.")
    elif modela_precizitate < bazes_precizitate:
        print("Secinājums: modelis nepārspēj bāzes līniju.")
    else:
        print("Secinājums: modelim ir tāda pati precizitāte kā bāzes līnijai.")


if __name__ == "__main__":
    main()
